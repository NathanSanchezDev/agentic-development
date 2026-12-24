package replay

import (
	"encoding/json"
	"os"
	"reflect"
	"testing"
)

type shipment struct {
	Warehouse string
	ID        string
	Units     int
}

type fixture struct {
	Name     string
	Start    map[string]int
	Events   []shipment
	Expected []map[string]int
}

type identity struct {
	warehouse string
	id        string
}

func TestScopedReplay(t *testing.T) {
	data, err := os.ReadFile("cases.json")
	if err != nil {
		t.Fatal(err)
	}
	var cases []fixture
	if err := json.Unmarshal(data, &cases); err != nil {
		t.Fatal(err)
	}
	if len(cases) == 0 {
		t.Fatal("empty case suite")
	}
	for _, c := range cases {
		t.Run(c.Name, func(t *testing.T) {
			if len(c.Events) != len(c.Expected) {
				t.Fatal("each event needs an expected snapshot")
			}
			stock := make(map[string]int)
			for name, initial := range c.Start {
				stock[name] = initial
			}
			seen := make(map[identity]bool)
			for i, event := range c.Events {
				key := identity{event.Warehouse, event.ID}
				if !seen[key] {
					stock[event.Warehouse] -= event.Units
					seen[key] = true
				}
				if !reflect.DeepEqual(stock, c.Expected[i]) {
					t.Fatalf("step %d expected %v, observed %v", i+1, c.Expected[i], stock)
				}
			}
		})
	}
}
