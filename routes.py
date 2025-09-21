from flask import Blueprint, jsonify,request
from models import Vehicle

# Create API v1 blueprint
api_v1 = Blueprint("api_v1", __name__, url_prefix="/v1")

@api_v1.route("/count", methods=["GET"])
def get_vehicle_count():
    """Get the total count of vehicles in the database"""
    try:
        count = Vehicle.objects.count()
        response = {
            "total_evs": count
        }
        return jsonify(response)
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

@api_v1.route("/avg-range", methods=["GET"])
def get_avg_range():
    """Get the average range of vehicles in the database"""
    pipeline = [
    {
        "$group": {
            "_id": None,
            "avgRange": {"$avg": "$electric_range"}
        }
    }
    ]

    result = Vehicle.objects.aggregate(*pipeline)
    avg_range = next(result, {}).get("avgRange", 0)
    response = {
        "avg_range": f"{avg_range} miles"
    }
    return jsonify(response)

@api_v1.route("/cafv-eligible", methods=["GET"])
def get_cafv_eligible():
    """Get the number of vehicles that are eligible for the CAFV program"""
   
    total_evs = Vehicle.objects.count()

    # vehicles with CAFV eligibility (case-insensitive regex match)
    cafv_count = Vehicle.objects(
        cafv_eligibility__icontains="clean alternative"
    ).count()

    cafv_pct = round((cafv_count / total_evs) * 100) if total_evs > 0 else 0

    response = {
        "cafv_eligible": cafv_pct
    }
    return jsonify(response)

@api_v1.route("/most-common-make", methods=["GET"])
def get_most_common_make():

    pipeline = [
        {"$group": {"_id": "$make", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 1}
    ]

    result = Vehicle.objects.aggregate(*pipeline)
    top_make = next(result, {}).get("_id", "-")

    response = {
        "most_common_make": top_make
    }
    return jsonify(response)

@api_v1.route("/distinct-utilities", methods=["GET"])
def get_distinct_utilities():
    pipeline = [
        {"$group": {"_id": "$electric_utility"}},
        {"$count": "distinct_utilities"}
    ]

    result = Vehicle.objects.aggregate(*pipeline)
    distinct_utilities_count = next(result, {}).get("distinct_utilities", 0)
    response = {
        "distinct_utilities": distinct_utilities_count
    }
    return jsonify(response)

@api_v1.route("county-ev-count", methods=["GET"])
def get_county_ev_count():
    pipeline = [
    {"$group": {"_id": "$county", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}
    ]

    result = Vehicle.objects.aggregate(*pipeline)

    county_counts = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(county_counts)

@api_v1.route("/electric-vehicle-type", methods=["GET"])
def get_electric_vehicle_type():
    pipeline = [
    {"$group": {"_id": "$electric_vehicle_type", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}
    ]

    result = Vehicle.objects.aggregate(*pipeline)

    ev_type_distribution = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(ev_type_distribution)


@api_v1.route("/top-makes-models", methods=["GET"])
def get_make_model_count():
    pipeline = [
    {
        "$group": {
            "_id": {
                "$concat": [
                    { "$toString": { "$ifNull": ["$make", ""] } },
                    " ",
                    { "$toString": { "$ifNull": ["$model", ""] } }
                ]
            },
            "count": {"$sum": 1}
        }
        },
        {"$sort": {"count": -1}},
        # {"$limit": 10}
    ]

    result = Vehicle.objects.aggregate(*pipeline)

    top_makes_models = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(top_makes_models)

@api_v1.route("/model-year-trend", methods=["GET"])
def get_model_year_trend():
    
    pipeline = [
        {"$group": {"_id": "$model_year", "count": {"$sum": 1}}},
        {"$sort": {"_id": 1}}
    ]

    result = Vehicle.objects.aggregate(*pipeline)

    year_trend = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(year_trend)

@api_v1.route("/electric-range-distribution", methods=["GET"])
def get_electric_range_distribution():
    pipeline = [
    {
        "$bucket": {
            "groupBy": "$electric_range",
            "boundaries": [0, 50, 100, 150, 200, 250, 300, 400],
            "default": "400+",
            "output": {"count": {"$sum": 1}}
        }
    }
    ]

    result = Vehicle.objects.aggregate(*pipeline)
    range_distribution = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(range_distribution)

@api_v1.route("/cafv-eligibility-by-county", methods=["GET"])
def get_cafv_eligibility_by_county():
    pipeline = [
    {
        "$group": {
            "_id": "$county",
            "total": {"$sum": 1},
            "cafv": {
                "$sum": {
                    "$cond": [
                        {
                            "$regexMatch": {
                                "input": "$clean_alternative_fuel_vehicle_(cafv)_eligibility",
                                "regex": "clean alternative",
                                "options": "i"
                            }
                        },
                        1,
                        0
                    ]
                }
            }
        }
    },
    {"$sort": {"total": -1}}
    ]

    result = Vehicle.objects.aggregate(*pipeline)
    cafv_by_county = [
        {"county": doc["_id"], "total": doc["total"], "cafv": doc["cafv"], "not_cafv": doc["total"] - doc["cafv"]}
        for doc in result
    ]
    return jsonify(cafv_by_county)

@api_v1.route("/utility-share", methods=["GET"])
def get_utility_share():

    pipeline = [
        {"$group": {"_id": "$electric_utility", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
    ]

    result = Vehicle.objects.aggregate(*pipeline)

    utility_share = {doc["_id"]: doc["count"] for doc in result}
    return jsonify(utility_share)

@api_v1.route("/map", methods=["GET"])
def get_map():
    try:
        # Parse query params with default values
        min_lon = float(request.args.get("minLng", 0))
        min_lat = float(request.args.get("minLat", 0))
        max_lon = float(request.args.get("maxLng", 0))
        max_lat = float(request.args.get("maxLat", 0))
        zoom = int(request.args.get("zoom", 10))
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid query params: {e}"}), 400

    print(f"Map API called with: zoom={zoom}, bounds=({min_lat}, {min_lon}) to ({max_lat}, {max_lon})")

    # ✅ Low zoom: return clusters
    if zoom < 10:
        # Dynamic precision based on zoom level
        if zoom < 4:
            precision = 0  # Very coarse clustering (1 degree)
        elif zoom < 6:
            precision = 1  # Coarse clustering (0.1 degree)
        elif zoom < 8:
            precision = 2  # Medium clustering (0.01 degree)
        else:
            precision = 3  # Fine clustering (0.001 degree)
            
        print(f"Using precision {precision} for zoom {zoom}")
        
        pipeline = [
            {
                "$match": {
                    "vehicle_location": {
                        "$geoWithin": {
                            "$box": [[min_lon, min_lat], [max_lon, max_lat]]
                        }
                    }
                }
            },
            {
                "$group": {
                    "_id": {
                        "lon": {
                            "$trunc": [
                                {"$arrayElemAt": ["$vehicle_location.coordinates", 0]},
                                precision
                            ]
                        },
                        "lat": {
                            "$trunc": [
                                {"$arrayElemAt": ["$vehicle_location.coordinates", 1]},
                                precision
                            ]
                        }
                    },
                    "count": {"$sum": 1}
                }
            },
            {
                "$sort": {"count": -1}  # Sort by count descending
            }
            # REMOVED THE LIMIT - This was likely causing the 20 cluster limit
        ]
        
        clusters = list(Vehicle.objects.aggregate(*pipeline))
        print(f"Found {len(clusters)} clusters")
        
        # Log first few clusters for debugging
        for i, cluster in enumerate(clusters[:5]):
            print(f"Cluster {i}: lat={cluster['_id']['lat']}, lon={cluster['_id']['lon']}, count={cluster['count']}")
        
        return jsonify([
            {"lat": c["_id"]["lat"], "lon": c["_id"]["lon"], "count": c["count"]}
            for c in clusters
        ])

    # ✅ High zoom: return raw points (limit 1000)
    else:
        vehicles = Vehicle.objects(
            vehicle_location__geo_within_box=[(min_lon, min_lat), (max_lon, max_lat)]
        ).only("make", "model", "vehicle_location")[:1000]

        print(f"Found {len(vehicles)} individual vehicles")
        
        return jsonify([
            {
                "lat": v.vehicle_location["coordinates"][1],
                "lon": v.vehicle_location["coordinates"][0],
                "make": v.make,
                "model": v.model
            }
            for v in vehicles
        ])