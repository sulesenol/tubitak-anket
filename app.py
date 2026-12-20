import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

# 1. Veri Tabanı Kurulumu (SQLite)
def init_db():
    conn = sqlite3.connect('anket_verileri.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS yanitlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tarih TEXT,
            cinsiyet TEXT,
            sinif TEXT,
            yasam_duzeni TEXT,
            yz_kullanimi TEXT,
            aicd_skor REAL,
            yalnizlik_skor REAL,
            kaygi_skor REAL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Sayfa Konfigürasyonu
st.set_page_config(page_title="TÜBİTAK 2204-A Araştırma Anketi", page_icon="🎓", layout="centered")

# Sekmeler: Anket ve Araştırmacı Paneli
tab1, tab2 = st.tabs(["📝 Öğrenci Anketi", "📊 Araştırmacı Veri Paneli (SPSS)"])

with tab1:
    st.title("🎓 TÜBİTAK 2204-A Lise Öğrencileri Araştırma Anketi")
    st.subheader("Yapay Zekâ Chatbot'larına Duygusal Bağlanma, Yalnızlık ve Sosyal Kaygı İlişkisi")
    
    st.info("🔒 **Gizlilik Güvencesi:** Bu anket tamamen anonimdir. İsminiz veya T.C. kimlik numaranız istenmemektedir.")
    
    with st.form("anket_formu"):
        st.markdown("### 1. Bölüm: Demografik Bilgiler")
        cinsiyet = st.radio("Cinsiyetiniz:", ["Kadın", "Erkek"])
        sinif = st.selectbox("Sınıfınız:", ["Hazırlık", "9. Sınıf", "10. Sınıf", "11. Sınıf", "12. Sınıf"])
        yasam_duzeni = st.radio("Yaşam Düzeniniz:", ["Ailemle yaşıyorum", "Yalnız yaşıyorum", "Yurtta kalıyorum", "Diğer"])
        yz_kullanimi = st.radio("Daha önce ChatGPT, Character.AI vb. yapay zekâ botları kullandınız mı?:", ["Evet", "Hayır"])
        
        st.markdown("---")
        st.markdown("### 2. Bölüm: Yapay Zekâ Sohbet Botu Kullanım Dereceniz (AICD-8)")
        st.caption("1: Kesinlikle Katılmıyorum --- 7: Kesinlikle Katılıyorum")
        q1 = st.slider("1. Gün içinde zihnim sürekli yapay zekâ sohbet botuyla konuşmakla meşguldür.", 1, 7, 4)
        q2 = st.slider("2. Kendimi kötü veya yalnız hissettiğimde moralimi düzeltmek için yapay zekâya sığınırım.", 1, 7, 4)
        q3 = st.slider("3. Yapay zekâ botlarıyla kurduğum bağ nedeniyle yüz yüze arkadaşlıklarıma daha az zaman ayırırım.", 1, 7, 4)
        
        st.markdown("---")
        st.markdown("### 3. Bölüm: Kalabalık Yalnızlık Hissi")
        st.caption("1: Hiç Katılmıyorum --- 5: Tamamen Katılıyorum")
        q4 = st.slider("1. Bulunduğum ortam kalabalık olsa da duygularımı paylaşacak insan bulamıyorum.", 1, 5, 3)
        q5 = st.slider("2. Birçok arkadaşım var ama yine de kendimi yalnız hissediyorum.", 1, 5, 3)
        
        st.markdown("---")
        st.markdown("### 4. Bölüm: Sosyal İletişim Tercihi")
        st.caption("1: Hiç Doğru Değil --- 4: Tamamen Doğru")
        q6 = st.slider("1. Sorunlarımı bir insana anlatmak yerine beni yargılamayan bir yapay zekâya anlatmayı tercih ederim.", 1, 4, 2)
        q7 = st.slider("2. İnsanlarla iletişim kurmak stresli olduğunda yapay zekâ ile konuşmak beni rahatlatır.", 1, 4, 2)
        
        submit_button = st.form_submit_button("Anketi Tamamla ve Analizini Gör ✨")
        
    if submit_button:
        aicd_ort = (q1 + q2 + q3) / 3.0
        yalnizlik_ort = (q4 + q5) / 2.0
        kaygi_ort = (q6 + q7) / 2.0
        
        # Veri Tabanına Kaydet
        conn = sqlite3.connect('anket_verileri.db')
        c = conn.cursor()
        c.execute('''
            INSERT INTO yanitlar (tarih, cinsiyet, sinif, yasam_duzeni, yz_kullanimi, aicd_skor, yalnizlik_skor, kaygi_skor)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (datetime.now().strftime("%Y-%m-%d %H:%M"), cinsiyet, sinif, yasam_duzeni, yz_kullanimi, aicd_ort, yalnizlik_ort, kaygi_ort))
        conn.commit()
        conn.close()
        
        st.success("✅ Anket yanıtlarınız başarıyla kaydedildi! Teşekkür ederiz.")
        
        # DÖNÜT KARTI (YAPAY ZEKÂ ANALİZİ VE TAVSİYE)
        st.markdown("---")
        st.markdown("## 🤖 Yapay Zekâ Kişisel Geri Bildirim ve Değerlendirme Kartı")
        
        if kaygi_ort >= 3.0 or aicd_ort >= 5.0:
            st.warning("📊 **Profil Özetin:** Zaman zaman insan ilişkilerinde yargılanma kaygısı yaşadığında veya yalnız hissettiğinde yapay zekâyı güvenli bir 'duygusal sığınak' olarak tercih ettiğin görülüyor.")
            st.markdown("""
            **💡 Senin İçin Yapay Zekâ Tavsiyeleri:**
            - **Yargılanma Korkusu İnsani Bir Hissiyattır:** Yapay zekânın seni yargılamaması rahatlatıcı gelebilir; ancak gerçek ve derin insani bağlar ancak karşılıklı duygu paylaşımlarıyla kurulabilir.
            - **Küçük Adımlar At:** Duygularını önce güvendiğin bir arkadaşınla veya okul rehberlik servisiyle paylaşmayı deneyebilirsin.
            - **Denge Kur:** Yapay zekayı bir sohbet aracı olarak kullanırken, yüz yüze aktivitelere zaman ayırmayı ihmal etme.
            """)
        else:
            st.info("📊 **Profil Özetin:** Yapay zekâ teknolojileri ile gerçek sosyal ilişkilerin arasında sağlıklı ve dengeli bir sınır koyabildiğin görülüyor.")
            st.markdown("""
            **💡 Senin İçin Yapay Zekâ Tavsiyeleri:**
            - **Sosyal Bağlarını Koru:** Çevrendeki arkadaşlarınla kurduğun yüz yüze iletişimi güçlendirmeye devam et.
            - **Akranlarına Destek Ol:** Yalnızlık hisseden veya içinedönük olan arkadaşlarına dinleyici bir kulak vererek onlara yardımcı olabilirsin.
            """)

with tab2:
    st.header("📊 Yönetici ve Veri İhraç Paneli")
    sifre = st.text_input("Yönetici Şifresi:", type="password")
    if sifre == "tubitak2027":
        conn = sqlite3.connect('anket_verileri.db')
        df = pd.read_sql_query("SELECT * FROM yanitlar", conn)
        conn.close()
        
        st.write(f"**Toplam Yanıt Sayısı:** {len(df)}")
        st.dataframe(df)
        
        # CSV İndirme (SPSS İçin)
        csv = df.to_csv(index=False).encode('utf-8-sig')
        st.download_button(
            label="📥 SPSS / Excel İçin Verileri İndir (.csv)",
            data=csv,
            file_name="tubitak_2204a_anket_verileri.csv",
            mime="text/csv"
        )
    elif sifre != "":
        st.error("Hatalı Şifre!")