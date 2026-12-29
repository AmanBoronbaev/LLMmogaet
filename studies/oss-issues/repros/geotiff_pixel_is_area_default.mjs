import { fromArrayBuffer, writeArrayBuffer } from 'geotiff';
const base = {
  width: 2, height: 2,
  ModelPixelScale: [0.01,0.02,0],
  ModelTiepoint: [0,0,0,74.58,42.87,0],
  GTModelTypeGeoKey: 2, GeographicTypeGeoKey: 4326
};
for (const key of [undefined,1,2]) {
  const metadata = key === undefined ? {...base} : {...base,GTRasterTypeGeoKey:key};
  const tiff = await writeArrayBuffer(new Uint8Array([1,2,3,4]), metadata);
  const image = await (await fromArrayBuffer(tiff)).getImage();
  console.log(key,image.getGeoKeys(), image.pixelIsArea());
}
