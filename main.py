# Öğrenci Not Yönetim Sistemi 

from functions import *  # Tüm fonk kullanmak için
load_data()
menu= """
1- Öğrenci ekle
2- Öğrenci sil
3- Öğrenci Güncelle
4- Öğrenciyi numarayla bul
5- Öğrenci listele
6- Ders ekle
7- Ders sil
8- Ders güncelle
9- Ders listele
10- Öğrenciyi derse kaydet
11- Öğrencilerin aldıkları dersleri listele
12- Not ekle
13- Not sil
14- Not güncelle
15- Öğrenci not raporu
0- Çıkış
"""
print(menu)

while True:
   try:
     secim=int(input("Yapmak istediğiniz işlemi seçin:"))
   except ValueError:
     print("Lütfen geçerli bir sayı girin..")
     continue #döngünün başına dön
  
   if secim == 0:
     print("Çıkış yapıldı..")
     break
   else:
      if secim < 0 or secim > 15:
         print("Geçersiz bir sayı..")
      elif secim == 1:
         add_student()
      elif secim == 2:
         delete_student()
      elif secim == 3:
         update_student()
      elif secim == 4:
         fnum_student()
      elif secim == 5:
         list_student()
      elif secim == 6:
         add_course()
      elif secim == 7:
         delete_course()
      elif secim == 8:
         update_course()
      elif secim == 9:
         list_courses()
      elif secim == 10:
         course_register()
      elif secim == 11:
         list_students_courses()
      elif secim == 12:
         add_grade()
      elif secim == 13:
         delete_grade()
      elif secim == 14:
         update_grade()
      elif secim == 15:
         student_report()
            
