# OData_API

![Tests](https://github.com/CoLAB-ATLANTIC/odata_api/actions/workflows/ci_utilities.yml/badge.svg)

OData Python API упрощает поиск и загрузку снимков миссий Copernicus Sentinel из
[Copernicus Data Space Ecosystem (CDSE)](https://dataspace.copernicus.eu/).

Поддерживаемые миссии:
  - SENTINEL-1
  - SENTINEL-2
  - SENTINEL-3
  - SENTINEL-5P
  - SENTINEL-6

## Об OData
[OData](https://documentation.dataspace.copernicus.eu/APIs/OData.html) обеспечивает
доступ к каталогу Copernicus Data Space по HTTPS. Это стандарт, одобренный ISO/IEC и OASIS,
основанный на RESTful API поверх HTTPS. Он позволяет создавать и изменять ресурсы,
идентифицируемые по URL и определённые в модели данных, с помощью простых HTTPS‑сообщений.


## Руководство по установке

1. Установите зависимости в активное окружение Python, с помощью pip:
    ```
    pip install -r requirements.txt
    ```
    или с помощью conda
    ```
    conda env update -f environment.yml
    ```

## Использование

Предоставляет простой в использовании Python API.

Пример запроса и загрузки для Sentinel‑1:

```python
from src.copernicus_api import Sentinel1API
from src.utils import to_openeo_wkt

api = Sentinel1API('user', 'password')

footprint = to_openeo_wkt('path/to/search_polygon.geojson')
specific_attrs = {
  'relativeOrbitNumber': [52, 118, 145],
  'sliceNumber': [7, 18],
  'orbitDirection': ['ASCENDING']
  }

products = api.query(
  start_time = '2024-01-01',
  end_time='2024-01-15',
  prod_type='GRD',
  exclude='COG',
  footprint=footprint,
  orderby='desc',
  limit=20,
  **specific_attrs
  )
  api.download_all(products, out_dir='path/to/out_dir')
  ```

Пример запроса и загрузки для Sentinel‑2:

```python
from src.copernicus_api import Sentinel2API
from src.utils import to_openeo_wkt

api = Sentinel2API('user', 'password')

footprint = to_openeo_wkt('path/to/search_polygon.shp')
specific_attrs = {
    'cloudCover' : [0, 30],
    'tileId' : ['29SNB', '29TLE', '29TLE']
}

products = api.query(
  start_time = '2024-01-01',
  end_time='2024-01-15',
  prod_type='L1C',
  footprint=footprint,
  limit=20,
  **specific_attrs
  )
  api.download_all(products, out_dir='path/to/out_dir')
  ```

## Вклад
Если хотите внести вклад в проект, пожалуйста, следуйте рекомендациям
из файла [CONTRIBUTING.md](CONTRIBUTING.md)
