# Öğrenci Not Yönetim Sistemi

## Proje Hakkında

Bu proje, Python kullanılarak geliştirilmiş terminal tabanlı bir Öğrenci Not Yönetim Sistemidir.

Projenin amacı; öğrenci ve ders bilgilerinin yönetilmesini, öğrencilerin derslere kaydedilmesini, not işlemlerinin gerçekleştirilmesini ve öğrenci başarı raporlarının oluşturulmasını sağlamaktır.

## Özellikler

### Öğrenci İşlemleri
- Öğrenci ekleme
- Öğrenci silme
- Öğrenci bilgilerini güncelleme
- Öğrencileri listeleme
- Öğrenci numarasına göre arama

### Ders İşlemleri
- Ders ekleme
- Ders silme
- Ders bilgilerini güncelleme
- Dersleri listeleme

### Ders Kayıt İşlemleri
- Öğrenciyi derse kaydetme
- Öğrencinin kayıtlı olduğu dersleri listeleme
- Tekrarlı ders kayıtlarını engelleme

### Not İşlemleri
- Vize ve final notu ekleme
- Not güncelleme
- Not silme
- Başarı durumunu hesaplama
- Öğrenci not raporu oluşturma

### Not Hesaplama Sistemi
- Vize notunun ağırlığı: %40
- Final notunun ağırlığı: %60
- Başarılı sayılmak için final notunun en az 50, ağırlıklı ortalamanın en az 60 olması gerekir.
- Genel not ortalaması ders kredilerine göre hesaplanır.

### Veri Yönetimi
- Veriler JSON dosyasında saklanır.
- Program açıldığında kayıtlı veriler yüklenir.
- Yapılan değişiklikler JSON dosyasına kaydedilir.
- Hatalı girişler için kontroller uygulanır.

## Kullanılan Teknolojiler
- Python
- JSON

## Proje Dosya Yapısı

```text
StudentGradeManagement/
│
├── data.py
├── functions.py
├── main.py
├── data.json
└── README.md
```

- `data.py`: Öğrenci ve ders verilerini içerir.
- `functions.py`: Projenin fonksiyonlarını ve JSON işlemlerini içerir.
- `main.py`: Ana menüyü ve programın çalıştırılmasını sağlar.
- `data.json`: Öğrenci ve ders verilerinin saklandığı dosyadır.

## Kurulum ve Çalıştırma

1. Projeyi GitHub üzerinden bilgisayarınıza indirin:

   ```bash
   git clone https://github.com/alpkirayzehra/StudentGradeManagement.git
   ```

2. Proje klasörüne girin:

   ```bash
   cd StudentGradeManagement
   ```

3. Programı çalıştırın:

   ```bash
   python main.py
   ```

## Geliştirme Amacı

Bu proje, Python programlama dilindeki temel ve orta seviye konuları uygulamalı olarak pekiştirmek amacıyla geliştirilmiştir. Fonksiyonlar, veri yapıları, hata yönetimi, dosya işlemleri ve JSON kullanımı gibi konuların yanı sıra modüler programlama ve veri yönetimi becerilerinin geliştirilmesi hedeflenmiştir.

