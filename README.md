Last updated: 2026-12-06

# مكتبة pydantic_geojson للغة APL

مكتبة pydantic_geojson للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_geojson`.

## التثبيت

```
عمار مكتبة تحميل pydantic_geojson
```

أو من داخل مشروعك:

```apl
استورد pydantic_geojson
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_geojson`، فلازم تكون متسطبة:

```
pip install pydantic_geojson
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 21، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_جيوجسون_بوليجون_بوليجون_موديل` | `pydantic_geojson.polygon.PolygonModel` | دالة |
| `بيدانتيك_جيوجسون_بوليجون_بوليجون_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.polygon.PolygonModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_بوينت_بوينت_موديل` | `pydantic_geojson.point.PointModel` | دالة |
| `بيدانتيك_جيوجسون_بوينت_بوينت_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.point.PointModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_جيوميتري_كوليكتيون_جيوميتري_كوليكتيون_موديل` | `pydantic_geojson.geometry_collection.GeometryCollectionModel` | دالة |
| `بيدانتيك_جيوجسون_جيوميتري_كوليكتيون_جيوميتري_كوليكتيون_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.geometry_collection.GeometryCollectionModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_سطر_نص_سطر_نص_موديل` | `pydantic_geojson.line_string.LineStringModel` | دالة |
| `بيدانتيك_جيوجسون_سطر_نص_سطر_نص_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.line_string.LineStringModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_فيتور_فيتور_موديل` | `pydantic_geojson.feature.FeatureModel` | دالة |
| `بيدانتيك_جيوجسون_فيتور_فيتور_موديل_فاليدات_نو_جيوميتري_ميمبيرس` | `pydantic_geojson.feature.FeatureModel.validate_no_geometry_members` | دالة |
| `بيدانتيك_جيوجسون_فيتور_كوليكتيون_فيتور_كوليكتيون_موديل` | `pydantic_geojson.feature_collection.FeatureCollectionModel` | دالة |
| `بيدانتيك_جيوجسون_فيتور_كوليكتيون_فيتور_كوليكتيون_موديل_فاليدات_نو_فوربيدين_ميمبيرس` | `pydantic_geojson.feature_collection.FeatureCollectionModel.validate_no_forbidden_members` | دالة |
| `بيدانتيك_جيوجسون_مولتي_بوليجون_فاليدات_بوليجون_رينجس` | `pydantic_geojson.multi_polygon.validate_polygon_rings` | دالة |
| `بيدانتيك_جيوجسون_مولتي_بوليجون_مولتي_بوليجون_موديل` | `pydantic_geojson.multi_polygon.MultiPolygonModel` | دالة |
| `بيدانتيك_جيوجسون_مولتي_بوليجون_مولتي_بوليجون_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.multi_polygon.MultiPolygonModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_مولتي_بوينت_مولتي_بوينت_موديل` | `pydantic_geojson.multi_point.MultiPointModel` | دالة |
| `بيدانتيك_جيوجسون_مولتي_بوينت_مولتي_بوينت_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.multi_point.MultiPointModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_مولتي_سطر_نص_فاليدات_لينيسترينج_كورديناتيس` | `pydantic_geojson.multi_line_string.validate_linestring_coordinates` | دالة |
| `بيدانتيك_جيوجسون_مولتي_سطر_نص_مولتي_سطر_نص_موديل` | `pydantic_geojson.multi_line_string.MultiLineStringModel` | دالة |
| `بيدانتيك_جيوجسون_مولتي_سطر_نص_مولتي_سطر_نص_موديل_فاليدات_نو_فيتور_ميمبيرس` | `pydantic_geojson.multi_line_string.MultiLineStringModel.validate_no_feature_members` | دالة |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_جيوميتري_نوع` | `pydantic_geojson.object_type.GeometryType` | دالة |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_LINE_نص` | `pydantic_geojson.object_type.LINE_STRING` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_LINE_نص` | `pydantic_geojson.object_type.MULTI_LINE_STRING` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_POINT` | `pydantic_geojson.object_type.MULTI_POINT` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_بوليجون` | `pydantic_geojson.object_type.MULTI_POLYGON` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_POINT` | `pydantic_geojson.object_type.POINT` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_بوليجون` | `pydantic_geojson.object_type.POLYGON` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_جيوميتري_كوليكتيون` | `pydantic_geojson.object_type.GEOMETRY_COLLECTION` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_فيتور` | `pydantic_geojson.object_type.FEATURE` | ثابت |
| `بيدانتيك_جيوجسون_وبجيكت_نوع_فيتور_كوليكتيون` | `pydantic_geojson.object_type.FEATURE_COLLECTION` | ثابت |
