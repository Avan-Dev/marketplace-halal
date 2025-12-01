import streamlit as st
from rdflib import Graph
from rdflib.plugins.sparql import prepareQuery
import pandas as pd
import os
from ontologi_halal import buat_ontologi_halal
from rdflib.namespace import RDF
from rdflib import Namespace

# ===============================
# Inisialisasi Ontologi
# ===============================
st.set_page_config(page_title="Marketplace Produk Halal Indonesia", layout="wide")

st.title("Marketplace Produk Halal Indonesia (Semantic Web)")
st.write("Aplikasi ini menampilkan hasil implementasi ontologi produk halal Indonesia menggunakan pendekatan Web Semantik.")
st.markdown("---")

# Membuat atau memuat ontologi
g = buat_ontologi_halal()

# ===============================
# Sidebar Menu
# ===============================
menu = st.sidebar.radio("Pilih Competency Question (CQ):", [
    "Semua Produk",
    "CQ1 - Produk per Lokasi",
    "CQ2 - Produk Bersertifikat",
    "CQ3 - Produsen tanpa Sertifikat",
    "CQ4 - Kategori dengan Produk Bersertifikat Terbanyak",
    "Jalankan Query SPARQL"
])

# ===============================
# CQ0 - Semua Produk
# ===============================
if menu == "Semua Produk":
    st.subheader("Semua Produk")

    q = prepareQuery("""
        PREFIX h: <http://example.org/halal#>
        SELECT ?produk ?kategori ?produsen ?lokasi
        WHERE {
            ?produk a h:Produk .
            ?produk h:memilikiKategori ?kategori .
            ?produk h:diproduksiOleh ?produsen .
            ?produsen h:berlokasiDi ?lokasi .
        }
    """)

    results = []
    for row in g.query(q):
        results.append([
            str(row.produk).split('#')[-1],
            str(row.kategori).split('#')[-1],
            str(row.produsen).split('#')[-1],
            str(row.lokasi).split('#')[-1]
        ])

    df = pd.DataFrame(results, columns=["Produk", "Kategori", "Produsen", "Lokasi"])
    st.dataframe(df, use_container_width=True)

# ===============================
# CQ1 - Produk per Lokasi
# ===============================
elif menu == "CQ1 - Produk per Lokasi":
    st.subheader("CQ1 - Produk per Lokasi")

    ns = Namespace("http://example.org/halal#")

    lokasi_list = sorted(set(
        str(lok).split('#')[-1]
        for lok in g.subjects(RDF.type, ns.Lokasi)
    ))

    lokasi = st.selectbox("Pilih Lokasi:", ["Semua"] + lokasi_list)

    if lokasi == "Semua":
        q_text = """
            PREFIX h: <http://example.org/halal#>
            SELECT ?produk ?produsen ?lokasi
            WHERE {
                ?produk a h:Produk .
                ?produk h:diproduksiOleh ?produsen .
                ?produsen h:berlokasiDi ?lokasi .
            }
        """
    else:
        q_text = f"""
            PREFIX h: <http://example.org/halal#>
            SELECT ?produk ?produsen ?lokasi
            WHERE {{
                ?produk a h:Produk .
                ?produk h:diproduksiOleh ?produsen .
                ?produsen h:berlokasiDi h:{lokasi} .
            }}
        """

    q = prepareQuery(q_text)
    results = []
    for row in g.query(q):
        results.append([
            str(row.produk).split('#')[-1],
            str(row.produsen).split('#')[-1],
            str(row.lokasi).split('#')[-1]
        ])

    st.dataframe(pd.DataFrame(results, columns=["Produk", "Produsen", "Lokasi"]), use_container_width=True)

# ===============================
# CQ2 - Produk Bersertifikat (Dengan Search)
# ===============================
elif menu == "CQ2 - Produk Bersertifikat":
    st.subheader("CQ2 - Produk Bersertifikat")

    q = prepareQuery("""
        PREFIX h: <http://example.org/halal#>
        SELECT ?produk ?nomor ?tanggal ?status
        WHERE {
            ?produk a h:Produk ;
                    h:memilikiSertifikat ?sert .
            ?sert h:memilikiNomorSertifikat ?nomor ;
                  h:tanggalTerbit ?tanggal ;
                  h:statusSertifikat ?status .
        }
    """)

    results = []
    for row in g.query(q):
        results.append([
            str(row.produk).split('#')[-1],
            str(row.nomor),
            str(row.tanggal),
            str(row.status)
        ])

    df = pd.DataFrame(results, columns=["Produk", "Nomor Sertifikat", "Tanggal Terbit", "Status"])

    # 🔍 Search input
    search = st.text_input("Cari Nomor Sertifikat:")

    if search:
        df = df[df["Nomor Sertifikat"].str.contains(search, case=False, na=False)]

    st.dataframe(df, use_container_width=True)

# ===============================
# CQ3 - Produsen tanpa Sertifikat (Dengan Search)
# ===============================
elif menu == "CQ3 - Produsen tanpa Sertifikat":
    st.subheader("CQ3 - Produsen tanpa Sertifikat")

    q = prepareQuery("""
        PREFIX h: <http://example.org/halal#>
        SELECT DISTINCT ?produsen ?produk
        WHERE {
            ?produk a h:Produk ;
                     h:diproduksiOleh ?produsen .
            FILTER NOT EXISTS { ?produk h:memilikiSertifikat ?s . }
        }
    """)

    results = []
    for row in g.query(q):
        results.append([
            str(row.produsen).split('#')[-1],
            str(row.produk).split('#')[-1]
        ])

    df = pd.DataFrame(results, columns=["Produsen", "Produk"])

    # 🔍 Search input
    search = st.text_input("Cari Nama Produsen:")

    if search:
        df = df[df["Produsen"].str.contains(search, case=False, na=False)]

    st.dataframe(df, use_container_width=True)


# ===============================
# CQ4 - Kategori dengan Produk Bersertifikat Terbanyak
# ===============================
elif menu == "CQ4 - Kategori dengan Produk Bersertifikat Terbanyak":
    st.subheader("CQ4 - Kategori dengan Produk Bersertifikat Terbanyak")

    q = prepareQuery("""
        PREFIX h: <http://example.org/halal#>
        SELECT ?kategori (COUNT(?produk) AS ?jumlah)
        WHERE {
            ?produk a h:Produk ;
                    h:memilikiKategori ?kategori ;
                    h:memilikiSertifikat ?sert .
        }
        GROUP BY ?kategori
        ORDER BY DESC(?jumlah)
    """)

    results = []
    for row in g.query(q):
        results.append([
            str(row.kategori).split('#')[-1],
            int(row.jumlah.toPython())
        ])

    df = pd.DataFrame(results, columns=["Kategori", "Jumlah Produk Bersertifikat"])

    st.bar_chart(df.set_index("Kategori"))
    st.dataframe(df, use_container_width=True)

# ===============================
# Jalankan Query SPARQL (Manual)
# ===============================
elif menu == "Jalankan Query SPARQL":
    st.subheader("Jalankan Query SPARQL (Uji Manual)")
    st.write("Menu ini digunakan untuk menjalankan file .sparql dari folder `queries/`.")

    queries_dir = "queries"
    if not os.path.exists(queries_dir):
        os.makedirs(queries_dir, exist_ok=True)
        st.info("Folder 'queries/' telah dibuat. Tambahkan file .sparql untuk menguji query.")

    sparql_files = [f for f in os.listdir(queries_dir) if f.endswith(".sparql")]
    if sparql_files:
        selected_query = st.selectbox("Pilih file SPARQL:", sparql_files)
        with open(os.path.join(queries_dir, selected_query), "r", encoding="utf-8") as f:
            query_text = f.read()
        st.code(query_text, language="sparql")

        if st.button("Jalankan Query"):
            try:
                q = prepareQuery(query_text)
                results = []
                for row in g.query(q):
                    results.append([str(x).split('#')[-1] for x in row])
                if results:
                    st.success("Hasil Query:")
                    st.dataframe(pd.DataFrame(results))
                else:
                    st.info("Tidak ada hasil untuk query ini.")
            except Exception as e:
                st.error(f"Terjadi kesalahan saat menjalankan query: {e}")
    else:
        st.info("Belum ada file .sparql di folder 'queries/'.")

