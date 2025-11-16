from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF, RDFS, XSD
import os

def buat_ontologi_halal():
    g = Graph()
    ns = Namespace("http://example.org/halal#")

    # Definisi Kelas
    for cls in ["Produk", "Kategori", "Produsen", "SertifikatHalal", "Lokasi"]:
        g.add((ns[cls], RDF.type, RDFS.Class))

    # Definisi Relasi
    for rel in ["memilikiKategori", "diproduksiOleh", "berlokasiDi",
                "memilikiSertifikat", "memilikiNomorSertifikat",
                "tanggalTerbit", "statusSertifikat"]:
        g.add((ns[rel], RDF.type, RDF.Property))

    # Data contoh (14 produk)
    data = [
        ("UMKM_KopiSejahtera", "Kopi_Arabica_Nusantara", "Minuman", "Surabaya", ("H-00123/MUI/2023", "2023-01-12", "aktif")),
        ("UMKM_RotiSehat", "Roti_Tepung_Ubi", "Makanan", "Jakarta", ("H-00234/MUI/2024", "2024-03-05", "aktif")),
        ("UMKM_KrimKosmetik", "Krim_Wajah_Alami", "Kosmetik", "Bandung", ("H-00345/MUI/2022", "2022-11-20", "kadaluarsa")),
        ("UMKM_TahuLestari", "Tahu_Goreng_Sapi", "Makanan", "Semarang", None),
        ("UMKM_SusuAlami", "Susu_Kedelai_Alami", "Minuman", "Yogyakarta", ("H-00456/MUI/2024", "2024-06-01", "aktif")),
        ("UMKM_BatikHalal", "Batik_Pakaian", "Pakaian", "Solo", None),
        ("UMKM_MaduMuria", "Madu_Asli_Muria", "Makanan", "Kudus", ("H-00567/MUI/2025", "2025-02-20", "aktif")),
        ("UMKM_KeripikKriuk", "Keripik_Talas", "Makanan", "Medan", None),
        ("UMKM_MinumanSejuk", "Sari_Buah_Nusantara", "Minuman", "Makassar", ("H-00678/MUI/2023", "2023-09-15", "aktif")),
        ("UMKM_SabunHerbal", "Sabun_Campora", "Kosmetik", "Bandung", None),
        ("UMKM_OlahanIkan", "Abon_Ikan_Serundeng", "Makanan", "Surabaya", ("H-00789/MUI/2024", "2024-02-10", "aktif")),
        ("UMKM_KueTradisional", "Kue_Nusantara", "Makanan", "Jakarta", None),
        ("UMKM_PeralatanDapur", "Alat_Dapur_Stainless", "Peralatan", "Bandung", ("H-00890/MUI/2024", "2024-07-01", "aktif")),
        ("UMKM_SusuKambing", "Susu_Kambing_Pasteur", "Minuman", "Medan", None),
    ]
    data += [
    ("UMKM_AbonSapiLezat", "Abon_Sapi_Lezat_Pedas", "Makanan", "Malang", ("H-00991/MUI/2023", "2023-05-12", "aktif")),
    ("UMKM_JamuSehat", "Jamu_Kunyit_Asam", "Minuman", "Yogyakarta", None),
    ("UMKM_CoklatNusantara", "Coklat_Kakao_Alami", "Makanan", "Bandung", ("H-01002/MUI/2024", "2024-01-21", "aktif")),
    ("UMKM_KueKeringBintang", "Kue_Kering_Cheese", "Makanan", "Jakarta", None),
    ("UMKM_TehWangi", "Teh_Jasmine_Premium", "Minuman", "Bogor", ("H-01083/MUI/2022", "2022-09-11", "kadaluarsa")),
    ("UMKM_BubukJaheHangat", "Jahe_Bubuk_Instan", "Minuman", "Garut", ("H-01120/MUI/2024", "2024-03-08", "aktif")),
    ("UMKM_RengginangKrupuk", "Rengginang_Balado", "Makanan", "Cirebon", None),
    ("UMKM_SambalDower", "Sambal_Cabe_Ijo", "Makanan", "Padang", ("H-01292/MUI/2023", "2023-10-30", "aktif")),
    ("UMKM_CraftBatikKu", "Batik_Tulis_Klasik", "Pakaian", "Pekalongan", None),
    ("UMKM_RotiManisJaya", "Roti_Manis_Coklat", "Makanan", "Surabaya", ("H-01345/MUI/2024", "2024-02-05", "aktif")),
    ("UMKM_MinyakKelapaAlami", "Minyak_Kelapa_Murni", "Peralatan", "Bali", ("H-01401/MUI/2023", "2023-08-19", "aktif")),
    ("UMKM_SnackTalasBogor", "Keripik_Talas_Bogor", "Makanan", "Bogor", None),
    ("UMKM_SusuSegarJaya", "Susu_Cair_Pasteurisasi", "Minuman", "Bandung", None),
    ("UMKM_MieRempahNusantara", "Mie_Rempaah_Bakar", "Makanan", "Medan", ("H-01521/MUI/2024", "2024-06-11", "aktif")),
    ("UMKM_OlauKosmetik", "Serum_Wajah_Alami", "Kosmetik", "Solo", None),
    ("UMKM_IkanAsapMaluku", "Ikan_Asap_Papua", "Makanan", "Ambon", None),
    ("UMKM_SirupBuahManis", "Sirup_Buah_Lokal", "Minuman", "Makassar", ("H-01678/MUI/2023", "2023-12-02", "aktif")),
    ("UMKM_MinyakHerbalSehat", "Minyak_Telom_Murni", "Herbal", "NTB", ("H-01790/MUI/2024", "2024-03-14", "aktif")),
    ("UMKM_GulaArenAsli", "Gula_Aren_Organik", "Makanan", "Banten", None),
    ("UMKM_PepesanSunda", "Pepes_Ikan_Sunda", "Makanan", "Bandung", ("H-01850/MUI/2024", "2024-04-22", "aktif")),
    ]
    # sumatera
    data += [
    ("UMKM_RendangPadangMaknyus", "Rendang_Asli_Padang", "Makanan", "Padang", ("H-02001/MUI/2024", "2024-02-14", "aktif")),
    ("UMKM_KopiGayoAceh", "Kopi_Gayo_Aceh_Arabica", "Minuman", "Aceh", ("H-02002/MUI/2023", "2023-11-20", "aktif")),
    ("UMKM_BikaAmbonLezat", "Bika_Ambon_Manis", "Makanan", "Medan", None),
    ("UMKM_keripikJengkol", "Keripik_Jengkol_Renyah", "Makanan", "Medan", None),
    ("UMKM_LempukDurianRiau", "Lempuk_Durian_Riau", "Makanan", "Pekanbaru", ("H-02003/MUI/2022", "2022-10-19", "kadaluarsa")),
    ("UMKM_KemplangPalembang", "Kemplang_Ikan_Asli", "Makanan", "Palembang", ("H-02004/MUI/2024", "2024-02-28", "aktif")),
    ("UMKM_TehTalangJambi", "Teh_Biru_Talang", "Minuman", "Jambi", None),
    ("UMKM_ManisanPalaLampung", "Manisan_Pala", "Makanan", "Lampung", ("H-02005/MUI/2023", "2023-06-11", "aktif")),
    ]

    # jawa (barat, tengah, timur)
    data += [
        ("UMKM_KeripikMelinjoSunda", "Emping_Melinjo_Sunda", "Makanan", "Bandung", None),
        ("UMKM_TahuBulattasik", "Tahu_Bulat_Gurih", "Makanan", "Tasikmalaya", None),
        ("UMKM_BatikCirebonHalus", "Batik_MegaMendung", "Pakaian", "Cirebon", ("H-02010/MUI/2024", "2024-03-02", "aktif")),
        ("UMKM_NasiJamblangKhas", "Nasi_Jamblang", "Makanan", "Cirebon", None),
        ("UMKM_AremAremJogja", "Arem_Arem_Tradisional", "Makanan", "Yogyakarta", ("H-02020/MUI/2023", "2023-10-05", "aktif")),
        ("UMKM_GudegBuNarti", "Gudeg_Kering", "Makanan", "Yogyakarta", None),
        ("UMKM_BatikSoloCantik", "Batik_Sogan_Klasik", "Pakaian", "Solo", None),
        ("UMKM_RotiMaryamSemarang", "Roti_Maryam_Lapis", "Makanan", "Semarang", ("H-02021/MUI/2024", "2024-01-09", "aktif")),
        ("UMKM_SemprongKudus", "Kue_Semprong", "Makanan", "Kudus", None),
        ("UMKM_PecelMadiun", "Bumbu_Pecel_Madiun", "Makanan", "Madiun", ("H-02022/MUI/2023", "2023-08-21", "aktif")),
        ("UMKM_BremMadiun", "Brem_Manis", "Makanan", "Madiun", None),
        ("UMKM_TapeBondowoso", "Tape_Singkong", "Makanan", "Bondowoso", ("H-02023/MUI/2024", "2024-03-18", "aktif")),
        ("UMKM_SambelBuRirin", "Sambal_Roasted_Chili", "Makanan", "Surabaya", None),
        ("UMKM_SiangSotoLamongan", "Soto_Ayam_Lamongan", "Makanan", "Lamongan", None),
    ]
    # BALI – NUSA TENGGARA (NTB, NTT)
    data += [
    ("UMKM_PieSusBali", "Pie_Susu_Original", "Makanan", "Denpasar", ("H-03001/MUI/2024", "2024-05-04", "aktif")),
    ("UMKM_KacangDisco", "Kacang_Disco_Bali", "Makanan", "Bali", None),
    ("UMKM_MaduSumbawa", "Madu_Hutan_Sumbawa", "Makanan", "Sumbawa", ("H-03002/MUI/2023", "2023-09-18", "aktif")),
    ("UMKM_KopiFloresNTT", "Kopi_Flores_Bajawa", "Minuman", "NTT", ("H-03003/MUI/2022", "2022-11-10", "kadaluarsa")),
    ("UMKM_SeiSapiKupang", "Daging_Sei_Asap", "Makanan", "Kupang", None),
    ]

    for produsen, produk, kategori, kota, cert in data:
        g.add((ns[produsen], RDF.type, ns.Produsen))
        g.add((ns[produk], RDF.type, ns.Produk))
        g.add((ns[kategori], RDF.type, ns.Kategori))
        g.add((ns[kota], RDF.type, ns.Lokasi))

        g.add((ns[produk], ns.diproduksiOleh, ns[produsen]))
        g.add((ns[produsen], ns.berlokasiDi, ns[kota]))
        g.add((ns[produk], ns.memilikiKategori, ns[kategori]))

        if cert:
            nomor, tgl, status = cert
            cert_id = f"Sertifikat_{nomor.replace('/', '_')}"
            g.add((ns[cert_id], RDF.type, ns.SertifikatHalal))
            g.add((ns[cert_id], ns.memilikiNomorSertifikat, Literal(nomor)))
            g.add((ns[cert_id], ns.tanggalTerbit, Literal(tgl, datatype=XSD.date)))
            g.add((ns[cert_id], ns.statusSertifikat, Literal(status)))
            g.add((ns[produk], ns.memilikiSertifikat, ns[cert_id]))

    return g


if __name__ == "__main__":
    g = buat_ontologi_halal()
    os.makedirs("data", exist_ok=True)
    g.serialize("data/halal_data.rdf", format="xml")
    g.serialize("data/halal_data.ttl", format="turtle")
    print(f"✅ Ontologi disimpan ke data/halal_data.rdf dan data/halal_data.ttl")
    print(f"Total triple: {len(g)}")
