# Global Mapper: KMZ для Trip Group
Global Mapper — коммерческая настольная программа; возможность экспорта зависит от лицензии/пробного режима. Покупка не требуется: бесплатная альтернатива — QGIS_GUIDE_RU.md.
1. На ПК загрузите эталонную карту, затем File → Rectify (Georeference) Imagery и выберите JPG/PNG. Либо при открытии файла выберите Manually Rectify Image.
2. Select Coordinate System → Geographic, WGS84. В Zoomed View щёлкните ориентир, затем тот же ориентир на Reference Images либо введите X/Lon и Y/Lat; Add Point to List. Повторите для 6–10 точек по всей карте. Сохраните GCP через File. Выберите аффинный метод (если назван иначе, ищите линейную полиномиальную модель первого порядка, не режим автоматической точной интерполяции всех точек). OK, проверьте независимые ориентиры. Сохранение workspace само по себе не создаёт геопривязанный файл.
3. Оставьте видимым только нужный растр. File → Export → Export Raster/Image Format или Web Format → KML/KMZ (название зависит от версии). Export Bounds — только нужная область. JPEG для непрозрачной карты, PNG для альфа-канала. Sample Spacing подберите так, чтобы длинная сторона была ≤4096 для одного изображения. Create Compressed KMZ включить; Clamp To Ground; Save Map Layout и Save Vector Data if Displayed выключить, если не нужны.
4. Для одной картинки отключите Super Overlay и tiling. Для плиток выбирайте размер ≤1024, если доступна обычная нарезка в один архив; проверьте, не получились отдельные KMZ или индекс NetworkLink. Если нет плоского варианта, экспортируйте GeoTIFF WGS84 и используйте бесплатный pack_flat.py. Super Overlay — отдельный тест, не основной вариант.
5. Для векторов настройте символы в Control Center/Options и атрибуты через Digitizer, затем File → Export → Web Format KML/KMZ (Vector Data Only). UTF-8, Create Compressed KMZ, Feature Descriptions с атрибутами, Use Displayed Point Symbols при необходимости. Отключите индекс, разбиение на отдельные файлы, replay tracks; clamp to ground. Проверьте Style, названия, описания и отверстия полигонов. 
6. На телефоне импортируйте готовый KMZ после выпуска функции; проверьте вкл/выкл, прозрачность и офлайн. 
Документация производителя:
https://support.globalmapper.com/hc/en-us/articles/53119751061780-Rectification
https://support.globalmapper.com/hc/en-us/articles/53119747480852-KML-KMZ
https://support.globalmapper.com/hc/en-us/articles/53119770501012-KML-KMZ
GUI не запускался; названия и наличие настроек могут отличаться по версии.
