import sqlite3
from datetime import datetime
import pandas as pd
import streamlit as st


# 1. Veri Tabanı İlklendirme (Eski Tabloyu Otomatik Tespit Edip Sıfırlayan Yapı)
def init_db():
  conn = sqlite3.connect('anket_verileri.db')
  c = conn.cursor()

  # Tablonun mevcut sütunlarını kontrol et
  c.execute('PRAGMA table_info(yanitlar)')
  columns = [row[1] for row in c.fetchall()]

  # Eğer eski 9 soruluk tablo kalmışsa ve yeni sütunlar yoksa eski tabloyu sil
  if columns and 'aicd_m8' not in columns:
    c.execute('DROP TABLE yanitlar')
    conn.commit()

  c.execute("""
        CREATE TABLE IF NOT EXISTS yanitlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tarih TEXT,
            cinsiyet TEXT,
            sinif TEXT,
            yasam_duzeni TEXT,
            yz_kullandiniz_mi TEXT,
            yz_kendini_acma INTEGER,
            yz_destek_alma INTEGER,
            aicd_m1 INTEGER, aicd_m2 INTEGER, aicd_m3 INTEGER, aicd_m4 INTEGER,
            aicd_m5 INTEGER, aicd_m6 INTEGER, aicd_m7 INTEGER, aicd_m8 INTEGER,
            aicd_ort REAL,
            yalnizlik_m1 INTEGER, yalnizlik_m2 INTEGER, yalnizlik_m3 INTEGER, yalnizlik_m4 INTEGER,
            yalnizlik_m5 INTEGER, yalnizlik_m6 INTEGER, yalnizlik_m7 INTEGER, yalnizlik_m8 INTEGER,
            yalnizlik_ort REAL,
            kaygi_m1 INTEGER, kaygi_m2 INTEGER, kaygi_m3 INTEGER, kaygi_m4 INTEGER,
            kaygi_ort REAL
        )
    """)
  conn.commit()
  conn.close()


init_db()

# Sayfa Yapılandırması
st.set_page_config(
    page_title="TÜBİTAK 2204-A Veri Toplama Anketi",
    page_icon="🎓",
    layout="centered",
)

# Sekmeler
tab1, tab2 = st.tabs(["📝 Öğrenci Anketi", "📊 Araştırmacı Veri Paneli (SPSS)"])

with tab1:
  st.title("🎓 TÜBİTAK 2204-A Lise Öğrencileri Araştırma Anketi")
  st.subheader(
      "Yapay Zekâ Chatbot'larına Duygusal Bağlanma, Yalnızlık ve Sosyal Kaygı"
      " İlişkisi Veri Toplama Anketi"
  )

  st.markdown("""
    **Bilgilendirilmiş Gönüllü Onam Formu**  
    Bu araştırma, lise öğrencilerinin yapay zekâ sohbet botları (ChatGPT, Character.AI, Gemini, Snapchat AI vb.) ile kurdukları duygusal etkileşim, yalnızlık algısı ve sosyal kaygı düzeyleri arasındaki ilişkiyi incelemek amacıyla TÜBİTAK 2204-A Bilimsel Araştırma Projeleri Rehberi ve Etik İlkelere uygun olarak yürütülmektedir. Ankette kişisel kimliğinizi ortaya çıkaracak hiçbir bilgi (ad, soyad, T.C. kimlik no) talep edilmemektedir. Yanıtlarınız tamamen gizli tutulacak, veriler yalnızca toplu istatistiksel analizlerde kullanılacaktır. Katılım tamamen gönüllülük esasına dayalıdır.
    """)

  onam = st.checkbox(
      "Yukarıdaki bilgilendirmeyi okudum, çalışmaya gönüllü olarak katılmayı"
      " onaylıyorum."
  )

  if onam:
    with st.form("tam_anket_formu"):
      st.markdown(
          "### Bölüm 1: Demografik Bilgiler ve Yapay Zekâ Kullanım Alışkanlıkları"
      )
      cinsiyet = st.radio(
          "1. Cinsiyetiniz:", ["Kadın", "Erkek"], index=None, horizontal=True
      )
      sinif = st.radio(
          "2. Sınıfınız:",
          ["Hazırlık", "9", "10", "11", "12"],
          index=None,
          horizontal=True,
      )
      yasam_duzeni = st.radio(
          "3. Yaşam Düzeniniz:",
          [
              "Ailemle yaşıyorum",
              "Yalnız yaşıyorum",
              "Öğrenci yurdunda yaşıyorum",
              "Diğer",
          ],
          index=None,
      )
      yz_kullanimi = st.radio(
          "4. Daha önce herhangi bir yapay zekâ sohbet botu (ChatGPT,"
          " Character.AI, Gemini, Snapchat AI vb.) kullandınız mı?:",
          ["Evet", "Hayır"],
          index=None,
          horizontal=True,
      )

      yz_kendini_acma = st.radio(
          "5. Son 1 ay içinde yapay zekâ sohbet botlarını kişisel duygu ve"
          " endişelerinizi paylaşmak (duygusal kendini açma) amacıyla ne"
          " sıklıkla kullandınız?:",
          options=[1, 2, 3, 4, 5],
          format_func=lambda x: {
              1: "1: Hiçbir zaman",
              2: "2: Nadiren",
              3: "3: Bazen",
              4: "4: Sık sık",
              5: "5: Her gün / Neredeyse her gün",
          }[x],
          index=None,
      )

      yz_destek_alma = st.radio(
          "6. Olumsuz bir duygu (üzüntü, kaygı, stres) yaşadığınızda destek"
          " veya tavsiye almak amacıyla yapay zekâ botlarına ne sıklıkla"
          " başvurdunuz?:",
          options=[1, 2, 3, 4, 5],
          format_func=lambda x: {
              1: "1: Hiçbir zaman",
              2: "2: Nadiren",
              3: "3: Bazen",
              4: "4: Sık sık",
              5: "5: Her gün / Neredeyse her gün",
          }[x],
          index=None,
      )

      st.markdown("---")
      st.markdown(
          "### Bölüm 2: Yapay Zekâ Sohbet Botu Bağımlılık Ölçeği (AICD-8)"
      )
      st.caption(
          "Seçenekler: 1: Kesinlikle Katılmıyorum --- 7: Kesinlikle Katılıyorum"
      )
      aicd1 = st.radio(
          "1. Gün içinde zihnim sürekli yapay zekâ sohbet botuyla konuşmakla"
          " meşguldür (Zihinsel Meşguliyet).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd2 = st.radio(
          "2. Yapay zekâ sohbet botlarını kullanmayı bırakmakta veya kullanım"
          " süremi sınırlandırmakta zorlanırım (Kontrol Kaybı).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd3 = st.radio(
          "3. Kendimi kötü, yalnız veya kaygılı hissettiğimde moralimi düzeltmek"
          " için yapay zekâ sohbet botlarına sığınırım (Duygu Durum"
          " Düzenleme).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd4 = st.radio(
          "4. Yapay zekâ sohbet botu kullanamadığım zamanlarda kendimi huzursuz,"
          " gergin veya yoksun hissederim (Yoksunluk).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd5 = st.radio(
          "5. Yapay zekâ sohbet botlarında vakit geçirmek uğruna günlük"
          " sorumluluklarımı veya derslerimi aksatırım (Çatışma).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd6 = st.radio(
          "6. Yapay zekâ botlarıyla kurduğum bağ nedeniyle yüz yüze"
          " arkadaşlıklarıma ve sosyal ilişkilerime daha az zaman ayırırım"
          " (Sosyal Çekilme).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd7 = st.radio(
          "7. Çevremdeki insanlar veya ailem yapay zekâ sohbet botlarını aşırı"
          " kullandığımı söyleyip endişelenmektedir (Dışsal Çatışma).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )
      aicd8 = st.radio(
          "8. Yapay zekâ sohbet botuyla konuşurken aldığım duygusal tatmin"
          " zamanla azalır ve daha fazla vakit geçirme ihtiyacı duyarım"
          " (Tolerans).",
          options=[1, 2, 3, 4, 5, 6, 7],
          horizontal=True,
          index=None,
      )

      st.markdown("---")
      st.markdown("### Bölüm 3: Kalabalık Yalnızlık Ölçeği")
      st.caption(
          "Seçenekler: 1: Hiç Katılmıyorum, 2: Katılmıyorum, 3: Kararsızım, 4:"
          " Katılıyorum, 5: Tamamen Katılıyorum"
      )
      y1 = st.radio(
          "1. Bulunduğum ortamda sosyal etkileşim ağını zayıf buluyorum.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y2 = st.radio(
          "2. Bulunduğum ortam kalabalık olsa da duygularımı paylaşacak insan"
          " bulamıyorum.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y3 = st.radio(
          "3. Bulunduğum ortamda yeterince anlaşılamadığımı düşünüyorum.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y4 = st.radio(
          "4. Birçok arkadaşım var ama yine de kendimi yalnız hissediyorum.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y5 = st.radio(
          "5. Kalabalık ortamlarda kendimi rahat ifade etmekten çekinirim.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y6 = st.radio(
          "6. Kalabalıkta iletişim kuracağım insanlar olsa da kendimi huzursuz"
          " hissederim.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y7 = st.radio(
          "7. Teknolojik cihazlarla vakit geçirmenin cazipliği nedeniyle"
          " yalnızlığım artmaktadır.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )
      y8 = st.radio(
          "8. Sosyal medya ve dijital araçlar nedeniyle toplumsal/akran"
          " bağlarımın zayıfladığını düşünüyorum.",
          options=[1, 2, 3, 4, 5],
          horizontal=True,
          index=None,
      )

      st.markdown("---")
      st.markdown(
          "### Bölüm 4: Sosyal Kaygı ve Yapay Zeka İnsanlaştırma / Duygusal"
          " Sığınak Boyutu"
      )
      st.caption(
          "Seçenekler: 1: Hiç Doğru Değil, 2: Biraz Doğru, 3: Büyük Oranda Doğru,"
          " 4: Tamamen Doğru"
      )
      k1 = st.radio(
          "1. İnsanlarla yüz yüze konuşurken yargılanma veya eleştirilme"
          " korkusu yaşarım.",
          options=[1, 2, 3, 4],
          horizontal=True,
          index=None,
      )
      k2 = st.radio(
          "2. Kişisel sorunlarımı bir insana anlatmak yerine beni yargılamayan"
          " bir yapay zekâya anlatmayı tercih ederim.",
          options=[1, 2, 3, 4],
          horizontal=True,
          index=None,
      )
      k3 = st.radio(
          "3. Yapay zekâ sohbet botu bana gerçek bir arkadaş veya sırdaşmış"
          " gibi hissettirmektedir.",
          options=[1, 2, 3, 4],
          horizontal=True,
          index=None,
      )
      k4 = st.radio(
          "4. İnsanlarla iletişim kurmak stresli olduğunda, yapay zekâ botu"
          " ile etkileşime geçmek beni rahatlatır.",
          options=[1, 2, 3, 4],
          horizontal=True,
          index=None,
      )

      submit = st.form_submit_button(
          "Anketi Tamamla ve Kişisel Analizi Gör ✨"
      )

    if submit:
      tum_yanitlar = [
          cinsiyet,
          sinif,
          yasam_duzeni,
          yz_kullanimi,
          yz_kendini_acma,
          yz_destek_alma,
          aicd1,
          aicd2,
          aicd3,
          aicd4,
          aicd5,
          aicd6,
          aicd7,
          aicd8,
          y1,
          y2,
          y3,
          y4,
          y5,
          y6,
          y7,
          y8,
          k1,
          k2,
          k3,
          k4,
      ]

      if None in tum_yanitlar:
        st.error(
            "⚠️ Lütfen anketi tamamlamak için tüm soruları yanıtlayınız."
        )
      else:
        aicd_ort = (
            sum([aicd1, aicd2, aicd3, aicd4, aicd5, aicd6, aicd7, aicd8]) / 8.0
        )
        yalnizlik_ort = sum([y1, y2, y3, y4, y5, y6, y7, y8]) / 8.0
        kaygi_ort = sum([k1, k2, k3, k4]) / 4.0

        # Veri Tabanına Güvenli Kayıt (Hata Durumunda Tabloyu Otomatik Yeniler)
        conn = sqlite3.connect("anket_verileri.db")
        c = conn.cursor()

        insert_query = """
            INSERT INTO yanitlar (
                tarih, cinsiyet, sinif, yasam_duzeni, yz_kullandiniz_mi, yz_kendini_acma, yz_destek_alma,
                aicd_m1, aicd_m2, aicd_m3, aicd_m4, aicd_m5, aicd_m6, aicd_m7, aicd_m8, aicd_ort,
                yalnizlik_m1, yalnizlik_m2, yalnizlik_m3, yalnizlik_m4, yalnizlik_m5, yalnizlik_m6, yalnizlik_m7, yalnizlik_m8, yalnizlik_ort,
                kaygi_m1, kaygi_m2, kaygi_m3, kaygi_m4, kaygi_ort
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        data_tuple = (
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            cinsiyet,
            sinif,
            yasam_duzeni,
            yz_kullanimi,
            yz_kendini_acma,
            yz_destek_alma,
            aicd1,
            aicd2,
            aicd3,
            aicd4,
            aicd5,
            aicd6,
            aicd7,
            aicd8,
            aicd_ort,
            y1,
            y2,
            y3,
            y4,
            y5,
            y6,
            y7,
            y8,
            yalnizlik_ort,
            k1,
            k2,
            k3,
            k4,
            kaygi_ort,
        )

        try:
          c.execute(insert_query, data_tuple)
          conn.commit()
        except sqlite3.OperationalError:
          c.execute("DROP TABLE IF EXISTS yanitlar")
          conn.commit()
          conn.close()
          init_db()
          conn = sqlite3.connect("anket_verileri.db")
          c = conn.cursor()
          c.execute(insert_query, data_tuple)
          conn.commit()
        finally:
          conn.close()

        st.success(
            "✅ Ankete katılımınız başarıyla kaydedildi. Bilimsel"
            " araştırmamıza sağladığınız değerli katkılar için teşekkür"
            " ederiz!"
        )

        # KİŞİSELLEŞTİRİLMİŞ YZ GERİ BİLDİRİM KARTI
        st.markdown("---")
        st.markdown("## 🤖 Yapay Zekâ Kişisel Değerlendirme ve Tavsiye Kartı")

        st.info(
            f"📊 **Ölçek Puan Özetiniz:**  \n- **AICD-8 YZ Bağımlılık Ortalama"
            f" Puanı:** {aicd_ort:.2f} / 7.00  \n- **Kalabalık Yalnızlık Ortalama"
            f" Puanı:** {yalnizlik_ort:.2f} / 5.00  \n- **Sosyal Kaygı & YZ"
            f" Sığınak Ortalama Puanı:** {kaygi_ort:.2f} / 4.00"
        )

        if kaygi_ort >= 2.5 or aicd_ort >= 4.5:
          st.warning(
              "🧠 **Kişisel Durum Analizi:** Olumsuz duygular yaşadığında veya"
              " insan ilişkilerinde yargılanma endişesi duyduğunda yapay zekâyı"
              " güvenli bir 'duygusal sığınak' olarak kullanma eğilimindesin."
          )
          st.markdown("""
                    **💡 Sana Özel Destekleyici Tavsiyeler:**
                    1. **Yargılanmama Hissi Rahatlatıcıdır:** Yapay zekânın seni eleştirmemesi güvende hissettirebilir; ancak gerçek duygusal tatmin ve anlaşılma hissi sadece karşılıklı insan ilişkilerinde gelişir.
                    2. **Adım Adım Paylaşım Yap:** Sırlarını veya endişelerini tek bir insana, örneğin okuldaki rehber öğretmene veya güvendiğin bir arkadaşına açarak başlayabilirsin.
                    3. **Gerçek Hayat Dengesini Koru:** Yapay zekâ sohbet süreni günlük belirli bir sınırda tutarak yüz yüze sosyalleşmeye zaman ayırmayı unutma.
                    """)
        else:
          st.success(
              "🧠 **Kişisel Durum Analizi:** Dijital teknolojiler ve yapay zekâ"
              " botları ile gerçek insan ilişkilerin arasında oldukça dengeli ve"
              " sağlıklı bir sınır kurmuşsun."
          )
          st.markdown("""
                    **💡 Sana Özel Tavsiyeler:**
                    1. **Akran İletişimini Sürdür:** Çevrendeki arkadaşlarınla derin sohbetler kurmaya devam et.
                    2. **Empatik Destek Ol:** Yalnızlık veya sosyal endişe yaşayan sınıf arkadaşlarına dinleyici bir kulak vererek destek olabilirsin.
                    """)
  else:
    st.warning(
        "Ankete başlamak için lütfen yukarıdaki bilgilendirmeyi okuyup onam"
        " kutucuğunu işaretleyin."
    )

with tab2:
  st.header("📊 Yönetici ve Veri İhraç Paneli")
  sifre = st.text_input("Yönetici Şifresi:", type="password")
  if sifre == "tubitak2027":
    conn = sqlite3.connect("anket_verileri.db")
    df = pd.read_sql_query("SELECT * FROM yanitlar", conn)
    conn.close()

    st.write(f"**Toplam Yanıt Sayısı:** {len(df)}")
    st.dataframe(df)

    csv = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="📥 SPSS / Excel İçin Verileri İndir (.csv)",
        data=csv,
        file_name="tubitak_2204a_anket_verileri.csv",
        mime="text/csv",
    )
  elif sifre != "":
    st.error("Hatalı Şifre!")
