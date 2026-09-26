# Object Storage Patterns

## Soft Delete via Dereference, Not a Synchronous Delete API

Don't build a delete operation that synchronously calls the storage provider's delete API in the application's critical path. Instead:

1. Remove the object's key/reference from the database and from any UI listing — the object is now unreachable from the application, which is the only thing the user-facing "delete" needs to guarantee.
2. Let the storage layer reclaim the actual bytes asynchronously via a **lifecycle policy** (S3 Lifecycle Rules, GCS Object Lifecycle Management, Azure Blob lifecycle management) — e.g. "expire objects with no application reference after N days," enforced by a periodic reconciliation job, or simply "expire objects in the `orphaned/` prefix after 7 days" if orphaned objects are moved there instead of left in place.

```typescript
// Application-level "delete" — dereference only, no synchronous storage call
async function deleteDocument(id: string) {
  await db.documents.delete({ id }); // object is now unreachable from the app
  // actual bytes reclaimed later by the bucket's lifecycle policy, not here
}
```

Why this beats a synchronous delete call: it removes a network dependency (and failure mode) from the user-facing delete path, and it naturally handles the case where a delete needs to be paired with a retention/legal-hold requirement — the lifecycle policy is the single place that enforces "how long do orphaned objects actually live," not scattered delete-call error handling throughout the app.

Trade-off to document explicitly in the architecture: this means storage cost is billed for orphaned objects during the retention window, and the lifecycle policy's window is a real data-retention decision (compliance-relevant), not just a cleanup convenience — call it out in the ADR when object storage handles anything containing PII.

## Reference

Applies to any object storage provider (S3, GCS, Azure Blob) and to Laravel's `Storage` facade over an S3-compatible disk — `Storage::disk('s3')->delete($path)` is the same anti-pattern if called synchronously from a controller instead of being deferred to a lifecycle rule or a queued cleanup job.
