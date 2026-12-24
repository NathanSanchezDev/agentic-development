using System;
using System.Windows.Forms;

namespace Handbook.WinFormsEvents
{
    // Exercise the real Click event without driving a desktop or sending OS input.
    internal sealed class TestButton : Button
    {
        public void RaiseClickForTest()
        {
            OnClick(EventArgs.Empty);
        }
    }

    internal sealed class LookupPanel : IDisposable
    {
        private readonly TestButton button = new TestButton();
        private readonly bool wireOnEveryBind;
        private readonly Action<string> lookup;
        private string selectedId;

        public LookupPanel(bool wireOnEveryBind, Action<string> lookup)
        {
            this.lookup = lookup;
            this.wireOnEveryBind = wireOnEveryBind;
            if (!wireOnEveryBind)
                button.Click += OnLookup;
        }

        public void Bind(string id)
        {
            selectedId = id;
            if (wireOnEveryBind)
                button.Click += OnLookup; // Deliberately broken control for this exercise.
        }

        private void OnLookup(object sender, EventArgs args)
        {
            lookup(selectedId);
        }

        public void Click()
        {
            button.RaiseClickForTest();
        }

        public void Dispose()
        {
            button.Dispose();
        }
    }

    internal static class Program
    {
        private static bool Check(string name, bool broken, int binds, int clicks, int expected)
        {
            int callbacks = 0;
            bool wrongSelection = false;
            string current = null;
            using (var panel = new LookupPanel(broken, delegate(string id)
            {
                callbacks++;
                if (id != current)
                    wrongSelection = true;
            }))
            {
                for (int i = 1; i <= binds; i++)
                {
                    current = "record-" + i;
                    panel.Bind(current);
                }
                for (int i = 0; i < clicks; i++)
                    panel.Click();
            }

            bool passed = callbacks == expected && !wrongSelection;
            Console.WriteLine("{0} {1} binds={2} clicks={3} callbacks={4} expected={5} wrongSelection={6}",
                passed ? "PASS" : "FAIL", name, binds, clicks, callbacks, expected, wrongSelection);
            return passed;
        }

        [STAThread]
        private static int Main()
        {
            bool ok = Check("first-bind", true, 1, 1, 1);
            ok &= Check("reproduce-duplicate", true, 2, 1, 2);
            ok &= Check("owned-once", false, 2, 1, 1);
            ok &= Check("two-intentional-clicks", false, 2, 2, 2);
            ok &= Check("bind-without-click", false, 3, 0, 0);
            return ok ? 0 : 1;
        }
    }
}
