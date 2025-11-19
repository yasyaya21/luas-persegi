import streamlit as st

# --- Fungsi Logika ---
def luas_persegi(sisi):
    """Menghitung luas persegi."""
    # Pastikan sisi adalah nilai positif sebelum perhitungan
    if sisi > 0:
        luas = sisi * sisi
        return luas
    return 0 # Mengembalikan 0 atau nilai default jika input tidak valid

# --- Antarmuka Streamlit ---

st.title('📐 Kalkulator Luas Persegi Sederhana')

# Input dari pengguna
# st.number_input memastikan input berupa angka
sisi = st.number_input(
    'Masukkan panjang sisi persegi:',
    min_value=0.0,  # Memastikan sisi minimal 0 (atau 1.0 jika tidak ingin sisi nol)
    step=0.1,       # Langkah penambahan/pengurangan
    format="%.2f"   # Format tampilan angka
)

# Tombol untuk melakukan perhitungan
if st.button('Hitung Luas'):
    # Panggil fungsi dan tampilkan hasilnya
    luas = luas_persegi(sisi)

    if sisi <= 0:
        st.error("Panjang sisi harus lebih besar dari nol.")
    else:
        # Menampilkan hasil dengan format yang lebih informatif
        st.success(f"Luas persegi dengan sisi **{sisi:.2f}** adalah **{luas:.2f}**")
        st.balloons()