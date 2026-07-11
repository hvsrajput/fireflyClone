import { Users, Shield, Share2 } from "lucide-react";
import { Separator } from "@/app/components/ui/separator";

const features = [
  {
    title: "Team Members",
    description: "Invite team members and manage roles and permissions",
    icon: Users,
  },
  {
    title: "Sharing & Collaboration",
    description: "Share meeting notes and collaborate with your team in real-time",
    icon: Share2,
  },
  {
    title: "Permissions & Access Control",
    description: "Configure who can view, edit, and delete meeting data",
    icon: Shield,
  },
];

export default function TeamPage() {
  return (
    <div className="px-4 md:px-8 py-6 max-w-3xl mx-auto">
      <h1 className="text-xl font-semibold text-foreground mb-1">Team</h1>
      <p className="text-sm text-muted-foreground mb-6">
        Manage your team, sharing, and collaboration settings.
      </p>

      <div className="space-y-1">
        {features.map((feature, i) => (
          <div key={feature.title}>
            <div className="py-4">
              <div className="flex items-center gap-3 mb-2">
                <div className="h-8 w-8 rounded-md bg-muted flex items-center justify-center">
                  <feature.icon className="h-4 w-4 text-muted-foreground" />
                </div>
                <h3 className="text-sm font-medium text-foreground">{feature.title}</h3>
              </div>
              <p className="text-xs text-muted-foreground mb-3">{feature.description}</p>
              <div className="rounded-md border border-dashed p-6 text-center">
                <p className="text-xs text-muted-foreground">Coming Soon</p>
              </div>
            </div>
            {i < features.length - 1 && <Separator />}
          </div>
        ))}
      </div>
    </div>
  );
}
