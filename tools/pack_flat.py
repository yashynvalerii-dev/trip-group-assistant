"""Convert a north-up EPSG:4326 RGB/RGBA GeoTIFF into a flat KMZ. pip install rasterio pillow numpy"""
import argparse, io, zipfile
import rasterio
from PIL import Image
import numpy as np
from xml.sax.saxutils import escape
p=argparse.ArgumentParser()
p.add_argument('input'); p.add_argument('output'); p.add_argument('--tile',type=int,default=1024)
a=p.parse_args()
with rasterio.open(a.input) as s:
    if s.crs is None or s.crs.to_epsg()!=4326 or s.transform.b or s.transform.d or s.transform.a<=0 or s.transform.e>=0:
        raise ValueError('Require north-up EPSG:4326 GeoTIFF; warp first')
    if s.count not in (3,4) or any(t!='uint8' for t in s.dtypes):
        raise ValueError('Require 8-bit RGB/RGBA raster')
    im=Image.fromarray(np.moveaxis(s.read(),0,-1))
    w,h=im.size
    if a.tile==0:
        im.thumbnail((4096,4096)); step=max(im.size)
    elif 1<=a.tile<=1024: step=a.tile
    else: raise ValueError('tile must be 0 or 1..1024')
    W,H=im.size
    if ((W+step-1)//step)*((H+step-1)//step)>100: raise ValueError('Too many tiles; downsample first')
    b=s.bounds
    overlays=[]
    with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED) as z:
        for y in range(0,H,step):
            for x in range(0,W,step):
                X,Y=min(x+step,W),min(y+step,H)
                west=b.left+(b.right-b.left)*x/W; east=b.left+(b.right-b.left)*X/W
                north=b.top-(b.top-b.bottom)*y/H; south=b.top-(b.top-b.bottom)*Y/H
                path=f'files/{x}_{y}.png'; buf=io.BytesIO(); im.crop((x,y,X,Y)).save(buf,format='PNG'); z.writestr(path,buf.getvalue())
                overlays.append(f'<GroundOverlay><name>{x}_{y}</name><color>ffffffff</color><Icon><href>{path}</href></Icon><LatLonBox><north>{north}</north><south>{south}</south><east>{east}</east><west>{west}</west></LatLonBox></GroundOverlay>')
        z.writestr('doc.kml','<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document>'+''.join(overlays)+'</Document></kml>')
import os
if os.path.getsize(a.output)>20_000_000: raise ValueError('Output exceeds 20 MB: reduce resolution before sharing')
