import { Separator } from "@/app/components/ui/separator";

const sections = [
  { title: "Profile", description: "Manage your account details and preferences" },
  { title: "Notifications", description: "Configure email and in-app notification preferences" },
  { title: "Billing", description: "View your subscription plan and payment history" },
  { title: "API Keys", description: "Manage API keys for integrations and automation" },
];

export default function SettingsPage() {
  return (
    <div className="px-4 md:px-8 py-6 max-w-3xl mx-auto">
      <h1 className="text-xl font-semibold text-foreground mb-1">Settings</h1>
      <p className="text-sm text-muted-foreground mb-6">
        Manage your account and application preferences.
      </p>

      <div className="space-y-1">
        {sections.map((section, i) => (
          <div key={section.title}>
            <div className="py-4">
              <h3 className="text-sm font-medium text-foreground">{section.title}</h3>
              <p className="text-xs text-muted-foreground mt-0.5">{section.description}</p>
              <div className="mt-3 rounded-md border border-dashed p-6 text-center">
                <p className="text-xs text-muted-foreground">Coming Soon</p>
              </div>
            </div>
            {i < sections.length - 1 && <Separator />}
          </div>
        ))}
      </div>
    </div>
  );
}
