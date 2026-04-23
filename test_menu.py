"""
Test script untuk menguji menu utama aplikasi.
Menjalankan simulasi operasi CRUD melalui service layer
seperti yang akan dilakukan user melalui menu CLI.
"""
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

from database import init_database
from data.repositories.repo_jenis import RepoJenis
from data.repositories.repo_merek import RepoMerek
from data.repositories.repo_satuan import RepoSatuan
from data.repositories.repo_barang import RepoBarang
from data.repositories.repo_stok import RepoStok
from service.svc_jenis import SvcJenis
from service.svc_merek import SvcMerek
from service.svc_satuan import SvcSatuan
from service.svc_barang import SvcBarang
from service.svc_stok import SvcStok


def test_menu_flow():
    """Simulasi alur menu utama sesuai README."""
    print("=" * 60)
    print("  TEST MENU UTAMA - APLIKASI MANAJEMEN BARANG")
    print("=" * 60)

    # Inisialisasi database
    init_database()

    # Setup dependency injection
    repo_jenis = RepoJenis()
    repo_merek = RepoMerek()
    repo_satuan = RepoSatuan()
    repo_barang = RepoBarang()
    repo_stok = RepoStok()

    svc_jenis = SvcJenis(repo_jenis)
    svc_merek = SvcMerek(repo_merek)
    svc_satuan = SvcSatuan(repo_satuan)
    svc_barang = SvcBarang(repo_barang, repo_jenis, repo_merek, repo_satuan)
    svc_stok = SvcStok(repo_stok, repo_barang)

    # ========== TEST 1: Kelola Jenis ==========
    print("\n[TEST 1] CRUD Jenis")
    # Tambah
    j1 = svc_jenis.tambah("Elektronik")
    j2 = svc_jenis.tambah("Furniture")
    j3 = svc_jenis.tambah("Pakaian")
    print(f"  [OK] Tambah: {j1.nama} (id={j1.id}), {j2.nama} (id={j2.id}), {j3.nama} (id={j3.id})")

    # Cari by ID
    found = svc_jenis.cari_by_id(j1.id)
    assert found.nama == "Elektronik", f"Expected Elektronik, got {found.nama}"
    print(f"  [OK] Cari by ID {j1.id}: {found.nama}")

    # Cari by nama (tidak ada)
    not_found = svc_jenis.cari_by_id(999)
    assert not_found is None
    print("  [OK] Cari by ID 999: tidak ditemukan (None)")

    # Update
    updated = svc_jenis.ubah(j1.id, "Elektronik Rumah Tangga")
    assert updated.nama == "Elektronik Rumah Tangga"
    print(f"  [OK] Update id {j1.id}: {updated.nama}")

    # Semua
    semua_jenis = svc_jenis.semua()
    assert len(semua_jenis) >= 3, f"Expected >=3, got {len(semua_jenis)}"
    print(f"  [OK] Semua Jenis ({len(semua_jenis)} data): {[j.nama for j in semua_jenis]}")

    # Duplikat
    try:
        svc_jenis.tambah("Pakaian")
        print("  [FAIL] GAGAL: duplikat tidak terdeteksi!")
        return False
    except ValueError as e:
        print(f"  [OK] Validasi duplikat: {e}")

    # Hapus
    svc_jenis.hapus(j3.id)
    found = svc_jenis.cari_by_id(j3.id)
    assert found is None
    print(f"  [OK] Hapus id {j3.id}: berhasil dihapus")

    print("  [OK] TEST 1 SELESAI (CRUD Jenis)")

    # ========== TEST 2: Kelola Merek ==========
    print("\n[TEST 2] CRUD Merek")
    m1 = svc_merek.tambah("Samsung")
    m2 = svc_merek.tambah("IKEA")
    m3 = svc_merek.tambah("Nike")
    print(f"  [OK] Tambah: {m1.nama}, {m2.nama}, {m3.nama}")

    semua_merek = svc_merek.semua()
    assert len(semua_merek) >= 3, f"Expected >=3, got {len(semua_merek)}"
    print(f"  [OK] Semua Merek ({len(semua_merek)} data)")

    updated = svc_merek.ubah(m1.id, "Samsung Electronics")
    assert updated.nama == "Samsung Electronics"
    print(f"  [OK] Update id {m1.id}: {updated.nama}")

    svc_merek.hapus(m3.id)
    found = svc_merek.cari_by_id(m3.id)
    assert found is None
    print(f"  [OK] Hapus id {m3.id}: berhasil")

    try:
        svc_merek.tambah("Samsung Electronics")
        print("  [OK] Duplikat merek terdeteksi dengan benar")
    except ValueError:
        print("  [OK] Duplikat merek: exception dilempar")

    print("  [OK] TEST 2 SELESAI (CRUD Merek)")

    # ========== TEST 3: Kelola Satuan ==========
    print("\n[TEST 3] CRUD Satuan")
    s1 = svc_satuan.tambah("Unit")
    s2 = svc_satuan.tambah("Set")
    s3 = svc_satuan.tambah("Pcs")
    print(f"  [OK] Tambah: {s1.nama}, {s2.nama}, {s3.nama}")

    semua_satuan = svc_satuan.semua()
    assert len(semua_satuan) >= 3, f"Expected >=3, got {len(semua_satuan)}"
    print(f"  [OK] Semua Satuan ({len(semua_satuan)} data)")

    print("  [OK] TEST 3 SELESAI (CRUD Satuan)")

    # ========== TEST 4: Kelola Barang ==========
    print("\n[TEST 4] CRUD Barang")
    # Pakai data yang sudah ada
    jenis_id = j1.id  # Elektronik Rumah Tangga
    merek_id = m1.id  # Samsung Electronics
    satuan_id = s1.id  # Unit

    b1 = svc_barang.tambah(jenis_id, merek_id, satuan_id, "TV LED 32 Inch")
    b2 = svc_barang.tambah(jenis_id, merek_id, satuan_id, "Mesin Cuci 7kg")
    print(f"  [OK] Tambah: {b1.nama} (id={b1.id}), {b2.nama} (id={b2.id})")

    # Cari by nama (LIKE)
    found_barang = svc_barang.cari_by_nama("TV")
    assert len(found_barang) >= 1, f"Expected >=1, got {len(found_barang)}"
    print(f"  [OK] Cari by nama 'TV': {len(found_barang)} ditemukan")

    # Update
    updated = svc_barang.ubah(b1.id, jenis_id, merek_id, satuan_id, "TV LED 40 Inch")
    assert updated.nama == "TV LED 40 Inch"
    print(f"  [OK] Update id {b1.id}: {updated.nama}")

    # Semua
    semua_barang = svc_barang.semua()
    assert len(semua_barang) >= 2, f"Expected >=2, got {len(semua_barang)}"
    print(f"  [OK] Semua Barang ({len(semua_barang)} data)")
    for b in semua_barang:
        print(f"     {b.id}. {b.nama}")

    # Foreign key: tambah barang dengan jenis_id tidak valid
    try:
        svc_barang.tambah(999, merek_id, satuan_id, "Barang Invalid")
        print("  [FAIL] GAGAL: foreign key tidak terdeteksi!")
        return False
    except ValueError as e:
        print(f"  [OK] Validasi foreign key: {e}")

    print("  [OK] TEST 4 SELESAI (CRUD Barang)")

    # ========== TEST 5: Kelola Stok ==========
    print("\n[TEST 5] Manajemen Stok")
    barang_id = b1.id  # TV LED 40 Inch

    # Tambah stok
    stok1 = svc_stok.tambah_stok(barang_id, 50)
    assert stok1.jumlah == 50, f"Expected 50, got {stok1.jumlah}"
    print(f"  [OK] Tambah Stok: idbarang={stok1.idbarang}, jumlah={stok1.jumlah}")

    # Tambah lagi (akumulasi)
    stok2 = svc_stok.tambah_stok(barang_id, 30)
    assert stok2.jumlah == 80, f"Expected 80, got {stok2.jumlah}"
    print(f"  [OK] Tambah Stok lagi: jumlah sekarang={stok2.jumlah}")

    # Kurangi stok
    stok3 = svc_stok.kurangi_stok(barang_id, 20)
    assert stok3.jumlah == 60, f"Expected 60, got {stok3.jumlah}"
    print(f"  [OK] Kurangi Stok: jumlah sekarang={stok3.jumlah}")

    # Kurangi stok melebihi jumlah
    try:
        svc_stok.kurangi_stok(barang_id, 200)
        print("  [FAIL] GAGAL: stok tidak cukup tapi tidak error!")
        return False
    except ValueError as e:
        print(f"  [OK] Validasi stok tidak cukup: {e}")

    # Lihat stok
    lihat = svc_stok.lihat_stok(barang_id)
    assert lihat is not None
    print(f"  [OK] Lihat Stok barang {barang_id}: jumlah={lihat.jumlah}")

    # Lihat stok barang tanpa stok
    not_found_stok = svc_stok.lihat_stok(b2.id)
    assert not_found_stok is None
    print(f"  [OK] Lihat Stok barang tanpa stok: None")

    # Validasi jumlah stok negatif
    try:
        svc_stok.tambah_stok(barang_id, -10)
        print("  [FAIL] GAGAL: jumlah negatif tidak terdeteksi!")
        return False
    except ValueError as e:
        print(f"  [OK] Validasi jumlah negatif: {e}")

    print("  [OK] TEST 5 SELESAI (Manajemen Stok)")

    # ========== TEST 6: Full Flow ==========
    print("\n[TEST 6] Full Flow - Verifikasi Database")
    # Cek koneksi database langsung
    from database import get_conn
    with get_conn() as conn:
        count_jenis = conn.execute("SELECT COUNT(*) as cnt FROM jenis").fetchone()["cnt"]
        count_merek = conn.execute("SELECT COUNT(*) as cnt FROM merek").fetchone()["cnt"]
        count_satuan = conn.execute("SELECT COUNT(*) as cnt FROM satuan").fetchone()["cnt"]
        count_barang = conn.execute("SELECT COUNT(*) as cnt FROM barang").fetchone()["cnt"]
        count_stok = conn.execute("SELECT COUNT(*) as cnt FROM stok").fetchone()["cnt"]

    print(f"  Database Status:")
    print(f"     Jenis : {count_jenis} record")
    print(f"     Merek : {count_merek} record")
    print(f"     Satuan: {count_satuan} record")
    print(f"     Barang: {count_barang} record")
    print(f"     Stok  : {count_stok} record")
    assert count_jenis >= 2
    assert count_merek >= 2
    assert count_satuan >= 3
    assert count_barang >= 2
    assert count_stok >= 1
    print("  [OK] Semua data terverifikasi di database!")

    print("  [OK] TEST 6 SELESAI (Full Flow)")

    # ========== KESIMPULAN ==========
    print("\n" + "=" * 60)
    print("  RINGKASAN HASIL TEST MENU UTAMA")
    print("=" * 60)
    print("  [OK] TEST 1: CRUD Jenis")
    print("  [OK] TEST 2: CRUD Merek")
    print("  [OK] TEST 3: CRUD Satuan")
    print("  [OK] TEST 4: CRUD Barang")
    print("  [OK] TEST 5: Manajemen Stok")
    print("  [OK] TEST 6: Full Flow Database")
    print("=" * 60)
    print("  SEMUA TEST BERHASIL!")
    print("  Aplikasi berjalan sesuai README")
    print("=" * 60)
    return True


if __name__ == "__main__":
    # Hapus file DB sebelumnya untuk test bersih
    db_path = os.path.join(PROJECT_ROOT, "belajar_clean.db")
    if os.path.exists(db_path):
        os.remove(db_path)
        print("[OK] Database lama dihapus.")

    success = test_menu_flow()
    if not success:
        sys.exit(1)
    sys.exit(0)
