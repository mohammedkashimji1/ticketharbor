export function bootstrapPlan(existingIds, refreshCore = false, pendingIds = []) {
  const existing = new Set(existingIds);
  const pending = new Set(pendingIds);
  return [
    { id: "TicketHarborIntake01", file: "01-intake.json", core: true },
    { id: "TicketHarborHandoff1", file: "02-handoff.json", core: true },
    { id: "TicketHarborEmail01", file: "03-email-optional.json", core: false },
    { id: "TicketHarborStatus01", file: "04-status.json", core: true },
  ].filter((flow) => !existing.has(flow.id) || (refreshCore && flow.core) || (flow.core && pending.has(flow.id)));
}
