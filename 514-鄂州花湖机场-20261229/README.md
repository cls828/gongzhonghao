# 514 · Earthlapse 与鄂州花湖机场

[阅读公众号发布版](./公众号发布版.md)

**[下载完整实验包（ZIP，约 28 MB）](./ezhou-514.zip?raw=true)**　｜　[九年对照图](./years.jpg)　｜　[27 景影像日期与编号](./dates.json)

下载后先解压，双击 `鄂州九年.html` 即可拖动年份、对比左右两侧。想在 QGIS 里看原图，可以加载 `tif` 下的九张 GeoTIFF。复算请在解压后的文件夹里运行脚本，样本数据随 ZIP 提供。

![2018 至 2026 年鄂州花湖机场秋季合成影像](./ezhou.gif)

Contains modified Copernicus Sentinel data 2018–2026.

2021 年三次观测都清晰有效的 662,230 个像元中，401,844 个像元的合成 RGB 与三次观测均不同，占 60.7%。这是逐通道取中位数的结果，不能解读为地面变化率。

## 换地点

使用 Python 3.11 以上版本和网络，在新目录执行，替换纬度、经度和输出名。数据目录、天气和网络变化都会影响输出。首次执行会联网，67 秒只代表这一次。

    python -m pip install earthlapse==0.1.7
    python -X utf8 -m earthlapse timelapse --center 30.34,115.04 --size 8km --from 2018 --to 2026 --months 9-11 --max-passes 3 --out ezhou.gif --sheet years.jpg --geotiff-dir tif --seconds 1

## 离线复算

装好 numpy 和 rasterio 后运行 python -X utf8 verify.py。dates.json 保存每年的日期、场景编号、三次均判为清晰有效的像元数及 RGB 与各次均不同的像元数。sample.npz 内 a 为 2021 年三次输入，日期顺序与 JSON 一致，mask 为共同有效范围，mid 为 Earthlapse 逐通道合成结果，均在后续显示处理之前。verify.py 独立排序取中值。合成图不宜用于确定竣工日期。三通道 GeoTIFF 不含近红外。

可选联网核查脚本 audit.py 为 0.1.7 编写，会重取影像，建议在副本中运行，输出至 rerun。实测范围 EPSG:32650，816 × 812，10 m。test.log 是首次生成记录。

Contains modified Copernicus Sentinel data 2018–2026.

- https://github.com/supremeinferno/earthlapse （MIT 适用于程序）
- https://earth-search.aws.element84.com/v1/ （遥感目录）
- https://www.ezhou.gov.cn/zt/zdzt/hkcs/xmjz/202207/t20220717_486012.html （校飞与投运记录）


ZIP 的 SHA-256 校验值为 `308a01bc4c031c57780692e437304e7b363f8e3af6f6213fab814ebf977b8095`。
