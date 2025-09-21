from mongoengine import Document, StringField, IntField, LongField, PointField


class Vehicle(Document):
    meta = {"collection": "vehicle"}

    census_tract_2020 = LongField(db_field="2020_census_tract", required=True)
    base_msrp = IntField(required=True)
    city = StringField(required=True)
    cafv_eligibility = StringField(db_field="clean_alternative_fuel_vehicle_(cafv)_eligibility", required=True)
    county = StringField(required=True)
    dol_vehicle_id = IntField(required=True)
    electric_range = IntField(required=True)
    electric_utility = StringField(required=True)
    electric_vehicle_type = StringField(required=True)
    legislative_district = IntField(required=True)
    make = StringField(required=True)
    model = StringField(required=True)
    model_year = IntField(required=True)
    postal_code = IntField(required=True)
    state = StringField(required=True)
    vin = StringField(db_field="vin_(1-10)", required=True)

    vehicle_location = PointField(required=True)

