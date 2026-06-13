@baseUrl = http://localhost:8000

GET http://localhost:8000/owners
HTTP 200
[Asserts]
jsonpath "$[0].id" == 42
jsonpath "$[1].id" == 77

GET http://localhost:8000/vehicles
HTTP 200
[Asserts]
jsonpath "$[0].id" == 1
jsonpath "$[0].owner_id" == 42
jsonpath "$[0].plate" == "ABC1D23"

GET http://localhost:8000/vehicles?owner_id=42
HTTP 200
[Asserts]
jsonpath "$[0].owner_id" == 42

GET http://localhost:8000/vehicles/1
HTTP 200
[Asserts]
jsonpath "$.id" == 1
jsonpath "$.name" == "Sprinter Executiva"
jsonpath "$.vehicle_type" == "van"

GET http://localhost:8000/vehicles?owner_id=999
HTTP 404
[Asserts]
jsonpath "$.detail" == "Owner not found"

POST http://localhost:8000/vehicles
Content-Type: application/json
{
  "owner_id": 42,
  "name": "Van Duplicada",
  "plate": "ABC1D23",
  "vehicle_type": "van",
  "seat_count": 12
}
HTTP 409
[Asserts]
jsonpath "$.detail" == "A vehicle with this plate is already registered"

POST http://localhost:8000/vehicles
Content-Type: application/json
{
  "owner_id": 42,
  "name": "Placa Invalida",
  "plate": "AB123CD",
  "vehicle_type": "car",
  "seat_count": 5
}
HTTP 422

GET http://localhost:8000/vehicles/1/coverage-areas
HTTP 200
[Asserts]
jsonpath "$[0].vehicle_id" == 1
jsonpath "$[0].city" == "Fortaleza"
jsonpath "$[0].state" == "CE"

POST http://localhost:8000/vehicles/1/coverage-areas
Content-Type: application/json
{
  "city": "Fortaleza",
  "state": "CE"
}
HTTP 409
[Asserts]
jsonpath "$.detail" == "This coverage area is already registered for this vehicle"

GET http://localhost:8000/vehicles/1/routes
HTTP 200
[Asserts]
jsonpath "$[0].vehicle_id" == 1
jsonpath "$[0].origin_city" == "Fortaleza"
jsonpath "$[0].destination_city" == "Natal"

POST http://localhost:8000/vehicles/1/routes
Content-Type: application/json
{
  "origin_city": "Fortaleza",
  "origin_state": "CE",
  "destination_city": "Fortaleza",
  "destination_state": "CE"
}
HTTP 422
[Asserts]
jsonpath "$.detail" == "Origin and destination cannot be the same"