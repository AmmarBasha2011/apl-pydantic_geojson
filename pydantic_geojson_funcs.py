"""مولّد تلقائياً — مكتبة pydantic_geojson لـ APL.

مكتبة pydantic_geojson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_geojson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_GEOJSON_FUNCS = {
    "بيدانتيك_جيوجسون_بوليجون_بوليجون_موديل": "pydantic_geojson.polygon.PolygonModel",
    "بيدانتيك_جيوجسون_بوليجون_بوليجون_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.polygon.PolygonModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_بوينت_بوينت_موديل": "pydantic_geojson.point.PointModel",
    "بيدانتيك_جيوجسون_بوينت_بوينت_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.point.PointModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_جيوميتري_كوليكتيون_جيوميتري_كوليكتيون_موديل": "pydantic_geojson.geometry_collection.GeometryCollectionModel",
    "بيدانتيك_جيوجسون_جيوميتري_كوليكتيون_جيوميتري_كوليكتيون_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.geometry_collection.GeometryCollectionModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_سطر_نص_سطر_نص_موديل": "pydantic_geojson.line_string.LineStringModel",
    "بيدانتيك_جيوجسون_سطر_نص_سطر_نص_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.line_string.LineStringModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_فيتور_فيتور_موديل": "pydantic_geojson.feature.FeatureModel",
    "بيدانتيك_جيوجسون_فيتور_فيتور_موديل_فاليدات_نو_جيوميتري_ميمبيرس": "pydantic_geojson.feature.FeatureModel.validate_no_geometry_members",
    "بيدانتيك_جيوجسون_فيتور_كوليكتيون_فيتور_كوليكتيون_موديل": "pydantic_geojson.feature_collection.FeatureCollectionModel",
    "بيدانتيك_جيوجسون_فيتور_كوليكتيون_فيتور_كوليكتيون_موديل_فاليدات_نو_فوربيدين_ميمبيرس": "pydantic_geojson.feature_collection.FeatureCollectionModel.validate_no_forbidden_members",
    "بيدانتيك_جيوجسون_مولتي_بوليجون_فاليدات_بوليجون_رينجس": "pydantic_geojson.multi_polygon.validate_polygon_rings",
    "بيدانتيك_جيوجسون_مولتي_بوليجون_مولتي_بوليجون_موديل": "pydantic_geojson.multi_polygon.MultiPolygonModel",
    "بيدانتيك_جيوجسون_مولتي_بوليجون_مولتي_بوليجون_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.multi_polygon.MultiPolygonModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_مولتي_بوينت_مولتي_بوينت_موديل": "pydantic_geojson.multi_point.MultiPointModel",
    "بيدانتيك_جيوجسون_مولتي_بوينت_مولتي_بوينت_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.multi_point.MultiPointModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_مولتي_سطر_نص_فاليدات_لينيسترينج_كورديناتيس": "pydantic_geojson.multi_line_string.validate_linestring_coordinates",
    "بيدانتيك_جيوجسون_مولتي_سطر_نص_مولتي_سطر_نص_موديل": "pydantic_geojson.multi_line_string.MultiLineStringModel",
    "بيدانتيك_جيوجسون_مولتي_سطر_نص_مولتي_سطر_نص_موديل_فاليدات_نو_فيتور_ميمبيرس": "pydantic_geojson.multi_line_string.MultiLineStringModel.validate_no_feature_members",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_جيوميتري_نوع": "pydantic_geojson.object_type.GeometryType",
}

PYDANTIC_GEOJSON_CONSTS = {
    "بيدانتيك_جيوجسون_وبجيكت_نوع_LINE_نص": "pydantic_geojson.object_type.LINE_STRING",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_LINE_نص": "pydantic_geojson.object_type.MULTI_LINE_STRING",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_POINT": "pydantic_geojson.object_type.MULTI_POINT",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_MULTI_بوليجون": "pydantic_geojson.object_type.MULTI_POLYGON",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_POINT": "pydantic_geojson.object_type.POINT",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_بوليجون": "pydantic_geojson.object_type.POLYGON",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_جيوميتري_كوليكتيون": "pydantic_geojson.object_type.GEOMETRY_COLLECTION",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_فيتور": "pydantic_geojson.object_type.FEATURE",
    "بيدانتيك_جيوجسون_وبجيكت_نوع_فيتور_كوليكتيون": "pydantic_geojson.object_type.FEATURE_COLLECTION",
}

IMPORT_MODULES = ['pydantic_geojson', 'pydantic_geojson.feature', 'pydantic_geojson.feature_collection', 'pydantic_geojson.geometry_collection', 'pydantic_geojson.line_string', 'pydantic_geojson.multi_line_string', 'pydantic_geojson.multi_point', 'pydantic_geojson.multi_polygon', 'pydantic_geojson.object_type', 'pydantic_geojson.point', 'pydantic_geojson.polygon']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_geojson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_GEOJSON_HELP = [
    "# pydantic_geojson - مكتبة pydantic_geojson للغة APL",
]

_PYDANTIC_GEOJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_geojson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_GEOJSON_CONSTS:
        return PYDANTIC_GEOJSON_CONSTS[word]
    if word in PYDANTIC_GEOJSON_FUNCS:
        return PYDANTIC_GEOJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_GEOJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_GEOJSON_TOKEN.sub(_pydantic_geojson_replace, text)
