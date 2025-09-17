# README — FLUXAI_V1/schemas/manifest.schema.json

**المسار:** `FLUXAI_V1/schemas/manifest.schema.json`  
**النوع:** `.json`

## الهدف العام
ملف إعدادات JSON.

## محتويات
```json
{
  "title": "Project Manifest Schema (placeholder)",
  "type": "object",
  "properties": {
    "manifest_schema": {
      "type": "string"
    },
    "project_version": {
      "type": "string"
    },
    "generated_at": {
      "type": "string"
    },
    "hash_algo": {
      "type": "string"
    },
    "files": {
      "type": "array"
    }
  },
  "required": [
    "manifest_schema",
    "generated_at",
    "files"
  ]
}
```