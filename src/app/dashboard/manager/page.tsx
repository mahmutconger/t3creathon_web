import { DashboardShell } from "@/components/dashboard-shell";
import { RoleGuard } from "@/components/role-guard";

export default function CompetitionManagerDashboard() {
  return (
    <RoleGuard requiredRole="COMPETITION_MANAGER">
      <DashboardShell role="COMPETITION_MANAGER">
        <p className="text-sm text-muted">
          Manage competitions, schedules, and event configuration.
        </p>
      </DashboardShell>
    </RoleGuard>
  );
}
