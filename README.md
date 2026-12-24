# Yapay Zekâ Destekli Yarışma Değerlendirme Sistemi

Teknoloji yarışmalarına gönderilen proje raporlarını ön incelemeden geçirip hakeme sunan web uygulaması prototipi. T3 Creathon için ekip projesi olarak geliştirildi. Son kararı her zaman hakem verir.

## Roller

| Rol | Yapabildikleri |
|---|---|
| Yarışma yöneticisi | Değerlendirme ölçütlerini tanımlama, rapor yükleme |
| Hakem | Raporları ve ön analizi inceleme, nihai kararı verme |
| Yarışmacı | Rapor durumunu ve geri bildirimi görüntüleme |
| Değerlendirme yöneticisi | Sayfası henüz yer tutucu |

## Projenin durumu

- Arayüz örnek veriyle çalışır, henüz arka uca bağlı değildir.
- Arka uçta JWT ile giriş, rol denetimi, rapor yükleme, ölçütler ve hakem kararı uçları vardır.
- Yapay zekâ analizi örnek sonuç üretir (`backend/app/services/ai.py`), gerçek bir model kullanılmaz.

## Teknolojiler

- **Arayüz:** Next.js 16, React 19, TypeScript, Tailwind CSS 4, Zustand, React Hook Form, Zod
- **Arka uç:** FastAPI, SQLAlchemy, SQLite, PyJWT, bcrypt
- **Test:** Jest, Testing Library, pytest

## Kurulum

Arayüz, <http://localhost:3000> adresinde açılır:

```bash
npm install
npm run dev
```

Arka uç, <http://localhost:8000/docs> adresinde API belgelerini sunar:

```bash
cd backend
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

İlk açılışta örnek kullanıcılar ve kategoriler oluşturulur.

> **Uyarı:** Örnek kullanıcı parolaları ve JWT anahtarı kaynak kodda yer alır. Bu sürüm yalnızca yerel geliştirme içindir, bu haliyle yayına alınmamalıdır.

## Testler

```bash
npm test                              # Arayüz
cd backend && python -m pytest        # Arka uç
```
