import { DashboardShell } from "@/components/dashboard-shell";
import { RoleGuard } from "@/components/role-guard";

export default function RefereeDashboard() {
  return (
    <RoleGuard requiredRole="REFEREE">
      <DashboardShell role="REFEREE">
        <p className="text-sm text-muted">
          Score live performances and enforce competition rules.
        </p>
      </DashboardShell>
    </RoleGuard>
  );
}
