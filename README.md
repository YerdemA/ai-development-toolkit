# 🚀 3 Adımda Verimli Yapay Zeka Kullanımı

Bu repo, yazılım geliştirme süreçlerinde yapay zeka araçları ile yaşanabilen "halüsinasyon görme", "projeyi bozma" veya "istenmeyen sonuçlar üretme" gibi sorunların önüne geçmek için tasarlanmış 3 adımlı bir metodolojiyi barındırır. Araçları bütün bir projeyi sıfırdan yazdırmak için kullananlara değil; kontrolü elinde tutarak yapay zekaya parça parça kod yazdıran, hata ayıklama (debug) yaptıran veya yol haritası çizdiren geliştiricilere hitap etmektedir.

## 📂 Repo İçeriği

- `project_mapper.py`: Projenizin dizin yapısını, gereksiz dosyaları atlayarak hızlıca haritalandıran Python betiği.
- `senior_auditor_prompt.md`: Projenizin mimarisini ve kalitesini denetlemesi için yapay zekaya verilecek "Kıdemli Denetçi" (Senior Auditor) rolünün şablonu.

---

## 🛠️ Adım 1: Proje Ağacını Çıkarma (`project_mapper.py`)

Yapay zekanın projenize tam hakim olabilmesi için genel bir bakış açısına ihtiyacı vardır. `project_mapper.py` betiği, proje klasörlerini gezerek `Project_Structure.md` adında hiyerarşik bir ağaç yapısı oluşturur. Betik çalışırken `bin`, `obj`, `node_modules`, `venv`, `__pycache__` ve `env` gibi dizinleri otomatik olarak hariç tutar.

Bu sayede, bu haritayı yapay zekaya göndererek projeyi çok daha hızlı ve net bir şekilde taramasını sağlayabilirsiniz.

**Kullanımı:**

```bash
python project_mapper.py --dir {Projenin_Klasör_Dizini}
```

## 🕵️ Adım 2: Kıdemli Denetçi Raporu `(senior_auditor_prompt.md`)

Projenizin ana klasörünü yapay zeka aracında (örn: Antigravity) açtıktan sonra, `senior_auditor_prompt.md` şablonunu kullanın. Bu şablon yapay zekayı bir "Kıdemli Yazılım Denetçisi ve Mimar" olarak konumlandırır ve projenizin "Nihai Durum Raporunu" oluşturmasını sağlar.

Şablonu kullanmadan önce projenize uygun şekilde şu konfigürasyonları doldurmalısınız:

- Proje Adı, Teknoloji Yığını, Kullanılan Mimari, Frontend-Backend İletişimi, Güvenlik Protokolleri.

**Raporun Sağladığı Çıktılar:**

- Yönetici Özeti (Executive Summary): Projenin genel mimari sağlığı ve tamamlanma yüzdesi tahmini.

- Mimari ve Bağımlılık Denetimi: Belirtilen mimariye uyum durumu ve tespit edilen katman ihlalleri.

- Güvenlik Denetimi (Security Audit): Kimlik doğrulama, token yönetimi, zafiyetler ve hard-coded veri analizi.

- Modül İlerleme Durumu: Tamamlanan, devam eden ve sadece model veya veritabanında olan modüller.

- Teknik Borç ve Acil Aksiyon Planı: Mimariyi düzeltmek ve stabilite sağlamak için atılması gereken en acil 3 adım.

**Bağlamı (Context) Koruma:**
Sohbet belleği şiştiğinde, her fazdan veya tamamlanan modülden sonra bu güncel raporu alıp yeni bir sohbete geçebilirsiniz. Böylece yapay zeka önceki bilgileri unutmaz ve projeye anında entegre olur.

## 🧹 Adım 3: Mesaj Düzenleme (Sohbet Temizliği)

Yapay zeka ile hata ayıklarken veya ilerlerken her adımda yeni bir mesaj atmak; sohbetin gereksiz uzamasına, belleğin şişmesine, token israfına ve geriye dönük kontrollerde kaotik bir ortama yol açar.

**Yanlış Kullanım:**
Hata aldınız -> Hatayı ilettiniz -> Çözümü buldunuz -> "Hatayı çözdüm, şimdi şunu yapalım." diyerek yeni bir mesaj attınız.

**Doğru Kullanım:**
Hata aldınız -> Hatayı ilettiniz -> Çözümü buldunuz -> Yeni mesaj atmak yerine önceki hata mesajınızı düzenleyerek şu metni yazın: "Şöyle bir hata aldım, bunu değiştirerek çözdüm. Şimdi sıradaki adıma geçelim.".

**Bu basit alışkanlık sayesinde, yapay zeka yaptığınız değişiklikten anında haberdar olur ve sohbet belleğiniz gereksiz yere şişmez.**
