import { DashboardShell } from "@/components/dashboard-shell";
import { RoleGuard } from "@/components/role-guard";

export default function CompetitorDashboard() {
  return (
    <RoleGuard requiredRole="COMPETITOR">
      <DashboardShell role="COMPETITOR">
        <p className="text-sm text-muted">
          View your schedule, submissions, and personal results.
        </p>
      </DashboardShell>
    </RoleGuard>
  );
}
