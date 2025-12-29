# Mortalite Hesaplama Kütüphanesi

Bu proje, aktüerya ve sigortacılık alanında kullanılan temel mortalite hesaplamalarını
Python programlama dili ile gerçekleştirmek amacıyla hazırlanmıştır.

## Amaç
Bu kütüphane, yaşam tabloları ve mortalite oranları kullanılarak yapılan
hesaplamaları sade ve anlaşılır bir şekilde sunmayı amaçlar.

## İçerik
Projede aşağıdaki hesaplamalar yer almaktadır:

- lx : x yaşındaki hayatta kalan kişi sayısı  
- dx : x yaşında ölen kişi sayısı  
- qx : x yaşında ölme olasılığı  
- px : x yaşında hayatta kalma olasılığı  
- npx : n yıl boyunca hayatta kalma olasılığı  
- nqx : n yıl içinde ölme olasılığı  
- ex : Beklenen yaşam süresi  

## Kullanım (örnek)

```python
from mortalite.hesaplamalar import lx, dx

print(lx(100000, 0.01))
print(dx(100000, 0.01))
