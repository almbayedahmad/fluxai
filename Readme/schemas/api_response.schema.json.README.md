# README — FLUXAI_V1/schemas/api_response.schema.json

**المسار:** `FLUXAI_V1/schemas/api_response.schema.json`  
**النوع:** `.json`

## الهدف العام
ملف إعدادات JSON.

## محتويات
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.local/schemas/api_response.schema.json",
  "title": "Contracts Extractor API Response",
  "type": "object",
  "required": [
    "entities",
    "spans",
    "links",
    "keyfacts",
    "tables"
  ],
  "properties": {
    "entities": {
      "type": "array"
    },
    "spans": {
      "type": "array"
    },
    "links": {
      "type": "array"
    },
    "keyfacts": {
      "type": "object"
    },
    "tables": {
      "type": "object",
      "properties": {
        "Parties": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "name",
              "role"
            ],
            "properties": {
              "name": {
                "type": "string"
              },
              "role": {
                "type": "string"
              }
            },
            "additionalProperties": true
          }
        },
        "Amounts": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "text",
              "value"
            ],
            "properties": {
              "text": {
                "type": "string"
              },
              "value": {
                "type": "number"
              },
              "currency": {
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "additionalProperties": true
          }
        },
        "Dates": {
          "type": "array",
          "items": {
            "type": "object",
            "required": [
              "text"
            ],
            "properties": {
              "text": {
                "type": "string"
              },
              "iso": {
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "addit
```