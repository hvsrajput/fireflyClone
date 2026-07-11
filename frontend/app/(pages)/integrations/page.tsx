import { Video, Calendar, BarChart3, Globe } from "lucide-react";
import { Button } from "@/app/components/ui/button";

const integrations = [
  { name: "Zoom", description: "Automatically record and transcribe Zoom meetings", icon: Video },
  { name: "Google Meet", description: "Connect Google Meet for instant transcription", icon: Globe },
  { name: "Google Calendar", description: "Sync meetings from your calendar", icon: Calendar },
  { name: "Salesforce CRM", description: "Push meeting notes and action items to Salesforce", icon: BarChart3 },
];

export default function IntegrationsPage() {
  return (
    <div className="px-4 md:px-8 py-6 max-w-4xl mx-auto">
      <h1 className="text-xl font-semibold text-foreground mb-1">Integrations</h1>
      <p className="text-sm text-muted-foreground mb-6">
        Connect your tools to automate meeting transcription and note-taking.
      </p>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {integrations.map((integration) => (
          <div
            key={integration.name}
            className="border rounded-lg p-5 bg-card"
          >
            <div className="flex items-center gap-3 mb-3">
              <div className="h-10 w-10 rounded-lg bg-muted flex items-center justify-center">
                <integration.icon className="h-5 w-5 text-muted-foreground" />
              </div>
              <div>
                <h3 className="text-sm font-medium">{integration.name}</h3>
              </div>
            </div>
            <p className="text-xs text-muted-foreground mb-4">{integration.description}</p>
            <Button variant="outline" size="sm" disabled className="text-xs">
              Coming Soon
            </Button>
          </div>
        ))}
      </div>
    </div>
  );
}
