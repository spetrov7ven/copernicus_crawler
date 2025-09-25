import yaml
import getpass
from src.copernicus_api import Sentinel2API
from src.geo_utils import to_openeo_wkt, geojson_to_shapefile

def load_settings(yaml_path="sentinel2_settings.yaml"):
    with open(yaml_path, "r") as f:
        return yaml.safe_load(f)

settings = load_settings()
# # Backward compatibility: accept both 'password' and legacy 'passsword'
# if 'password' not in settings and 'passsword' in settings:
#     settings['password'] = settings['passsword']
parameters = {
    'login':  settings.get('login', ''),
    'password': settings.get('password', ''),
    'footprint': settings.get('footprint', ''),
    'output_dir': settings.get('output_dir', ''),
    'start_time': settings.get('start_time', ''),
    'end_time': settings.get('end_time', ''),
    'prod_type': settings.get('prod_type', ''),
    'limit': settings.get('limit', 50),
    'cloud_cover': settings.get('cloud_cover', [0, 10]),
    'threads': settings.get('threads', 2)
}

# Check essentials parameters
required_params = ['login', 'password', 'footprint', 'output_dir', 'start_time', 'end_time', 'prod_type']
for param in required_params:
    if not parameters.get(param, '').strip():
        if param == 'login':
            parameters['login'] = input("Enter your Copernicus API login: ").strip()
            if not parameters['login']:
                raise ValueError("Login cannot be empty.")
        elif param == 'password':
            parameters['password'] = getpass.getpass("Enter your Copernicus API password: ").strip()
            if not parameters['password']:
                raise ValueError("Password cannot be empty.")
        else:
            raise ValueError(f"Parameter '{param}' cannot be empty.")

# Main code
api = Sentinel2API(parameters.get('login'), parameters.get('password'))

footprint = to_openeo_wkt(
                          geojson_to_shapefile(parameters.get('footprint'))
                         )
products = api.query(
    start_time = parameters.get('start_time'),
    end_time=parameters.get('end_time'),
    prod_type=parameters.get('prod_type'),
    footprint=footprint,
    limit=parameters.get('limit'),
    **{'cloudCover' : parameters.get('cloud_cover')}
    )
api.download_all(products, out_dir=parameters.get('output_dir'), threads=parameters.get('threads'))