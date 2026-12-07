import streamlit as st
import numpy as np
import sympy as sp
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from scipy.integrate import quad, solve_ivp

# ==========================================
# KONFIGURASI HALAMAN UTAMA
# ==========================================
st.set_page_config(
    page_title="Smart Calculus with Python",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SIDEBAR NAVIGASI (15 MENU WAJIB TAS)
# ==========================================
st.sidebar.title("📐 SMART CALCULUS")
st.sidebar.caption("From Mathematical Theory to Coding, Visualization, and Interactive Learning")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Pilih Menu Pembelajaran:",
    [
        "1. Home",
        "2. Learning Materials",
        "3. Mathematical Equations",
        "4. Worked Examples",
        "5. Function Explorer",
        "6. Interactive Visualization",
        "7. Calculus Simulator",
        "8. Parameter Exploration",
        "9. Numerical Laboratory",
        "10. Python Code",
        "11. Real-Life Applications",
        "12. Practice and Quiz",
        "13. Learning Feedback",
        "14. References",
        "15. About Developer"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("Prodi S1 Pendidikan Matematika\nUniversitas Kristen Satya Wacana (UKSW)")

# ==========================================
# 1. HOME
# ==========================================
if menu == "1. Home":
    st.title("🎓 SMART CALCULUS WITH PYTHON")
    st.subheader("Media Pembelajaran Kalkulus Interaktif Berbasis Komputasi Simbolik & Numerik")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        Selamat datang di **Smart Calculus with Python**! Platform pembelajaran digital ini dirancang 
        untuk menjembatani pemahaman **teori matematis**, **penurunan persamaan**, **algoritma komputasi Python**, 
        dan **visualisasi interaktif** dalam satu lingkungan belajar terpadu.
        
        **Alur Pembelajaran Utama:**
        > *Konsep Matematika $\\rightarrow$ Derivasi Persamaan $\\rightarrow$ Desain Algoritma $\\rightarrow$ Coding Python $\\rightarrow$ Visualisasi & Simulasi $\\rightarrow$ Interpretasi Matematis*
        
        Gunakan panel navigasi di sebelah kiri untuk menjelajahi **15 modul interaktif** yang mencakup 
        Fondasi Fungsi, Limit, Kalkulus Diferensial, Kalkulus Integral, Deret Tak Hingga, hingga Persamaan Diferensial dan Optimasi AI.
        """)
    with col2:
        st.success("**Identitas Proyek:**\n\n- **Mata Kuliah:** Kalkulus / Komputasi Matematika\n- **Institusi:** S1 Pendidikan Matematika UKSW\n- **Cakupan:** 30 Bab Terintegrasi")
        st.metric(label="Total Topik Terintegrasi", value="30 Bab", delta="6 Bagian Utama")

# ==========================================
# 2. LEARNING MATERIALS
# ==========================================
elif menu == "2. Learning Materials":
    st.title("📚 Learning Materials (Peta Materi 30 Bab)")
    st.write("Pilih bagian materi di bawah ini untuk melihat ringkasan capaian pembelajaran dan struktur topik dari buku *Calculus with Python*:")
    
    bagian = st.selectbox(
        "Pilih Bagian Buku:",
        [
            "Bagian I: Fondasi Matematika dan Komputasi Python (Bab 1–5)",
            "Bagian II: Limit dan Kekontinuan Fungsi (Bab 6–10)",
            "Bagian III: Kalkulus Diferensial dan Aplikasinya (Bab 11–18)",
            "Bagian IV: Kalkulus Integral dan Integrasi Numerik (Bab 19–22)",
            "Bagian V: Aplikasi Integral dalam Geometri dan Fisika (Bab 23–25)",
            "Bagian VI: Teknik Integrasi, Deret Tak Hingga, & Persamaan Diferensial (Bab 26–30)"
        ]
    )
    
    if "Bagian I:" in bagian:
        st.markdown("""
        ### Bagian I: Fondasi Matematika dan Komputasi Python
        - **Bab 1:** Ekosistem Python (`NumPy`, `SymPy`, `Matplotlib`) untuk Komputasi Matematis
        - **Bab 2:** Sistem Bilangan Real, Pertidaksamaan, dan Nilai Mutlak
        - **Bab 3:** Fungsi, Domain, Range, Operasi Fungsi, dan Fungsi Invers
        - **Bab 4:** Fungsi Transenden (Trigonometri, Eksponensial, dan Logaritma)
        - **Bab 5:** Transformasi Grafik Fungsi dan Pemodelan Kurva
        """)
    elif "Bagian II:" in bagian:
        st.markdown("""
        ### Bagian II: Limit dan Kekontinuan Fungsi
        - **Bab 6:** Konsep Intuitif Limit dan Pendekatan Numerik/Grafis
        - **Bab 7:** Hukum-Hukum Limit dan Teknik Aljabar Penyelesaian Limit
        - **Bab 8:** Definisi Presisi Limit ($\\varepsilon - \\delta$)
        - **Bab 9:** Limit Tak Hingga dan Limit di Ketakhinggaan (Asimtot)
        - **Bab 10:** Kekontinuan Fungsi, Teorema Nilai Antara, dan Metode Bagi Dua
        """)
    elif "Bagian III:" in bagian:
        st.markdown("""
        ### Bagian III: Kalkulus Diferensial dan Aplikasinya
        - **Bab 11–14:** Definisi Turunan, Aturan Diferensiasi, Aturan Rantai, Turunan Implisit, dan Laju Terkait
        - **Bab 15–18:** Linearisasi, Teorema Nilai Rata-Rata, Uji Turunan Pertama/Kedua, Optimasi, Metode Newton-Raphson, dan *Gradient Descent* AI
        """)
    elif "Bagian IV:" in bagian:
        st.markdown("""
        ### Bagian IV: Kalkulus Integral dan Integrasi Numerik
        - **Bab 19:** Anti-Turunan dan Integral Tak Tentu
        - **Bab 20:** Notasi Sigma, Jumlah Riemann, dan Integral Tentu
        - **Bab 21:** Teorema Fundamental Kalkulus (Bagian I & II) dan Metode Substitusi
        - **Bab 22:** Integrasi Numerik (Aturan Trapesium dan Aturan Simpson) serta Analisis Galat
        """)
    elif "Bagian V:" in bagian:
        st.markdown("""
        ### Bagian V: Aplikasi Integral dalam Geometri dan Fisika
        - **Bab 23:** Luas Daerah di Antara Dua Kurva dan Volume Benda Putar (Cakram, Cincin, Kulit Tabung)
        - **Bab 24:** Usaha (*Work*), Pemompaan Fluida, dan Gaya Hidrostatik
        - **Bab 25:** Momen, Pusat Massa (Sentroid), dan Nilai Rata-Rata Fungsi
        """)
    else:
        st.markdown("""
        ### Bagian VI: Teknik Integrasi Lanjutan, Deret Tak Hingga, & Persamaan Diferensial
        - **Bab 26:** Integrasi Parsial, Substitusi Trigonometri, dan Dekomposisi Pecahan Parsial
        - **Bab 27:** Barisan dan Deret Tak Hingga serta Uji Kekonvergenan
        - **Bab 28:** Deret Pangkat, Deret Taylor, dan Deret Maclaurin
        - **Bab 29:** Pengantar Persamaan Diferensial, Medan Arah (*Slope Field*), dan Metode Euler
        - **Bab 30:** Persamaan Diferensial Terpisah, Linear Orde Pertama, dan Pemodelan Dinamis
        """)

# ==========================================
# 3. MATHEMATICAL EQUATIONS
# ==========================================
elif menu == "3. Mathematical Equations":
    st.title("∑ Mathematical Equations (Kumpulan Teorema & Rumus Baku)")
    tab1, tab2, tab3, tab4 = st.tabs(["Limit & Turunan", "Integral", "Deret Taylor", "Persamaan Diferensial"])
    
    with tab1:
        st.subheader("Definisi Limit & Turunan")
        st.latex(r"\lim_{x \to c} f(x) = L \iff \forall \varepsilon > 0, \exists \delta > 0 \text{ s.t. } 0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon")
        st.latex(r"f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}")
        st.latex(r"\text{Aturan Rantai: } \frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)")
        st.latex(r"\text{Newton-Raphson: } x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}")
        
    with tab2:
        st.subheader("Teorema Fundamental Kalkulus & Aplikasi")
        st.latex(r"\int_{a}^{b} f(x)\,dx = F(b) - F(a), \quad \text{dengan } F'(x) = f(x)")
        st.latex(r"\text{Integrasi Parsial: } \int u\,dv = uv - \int v\,du")
        st.latex(r"\text{Volume Cakram: } V = \pi \int_{a}^{b} [f(x)]^2\,dx, \quad \text{Kulit Tabung: } V = 2\pi \int_{a}^{b} x f(x)\,dx")
        
    with tab3:
        st.subheader("Deret Taylor & Maclaurin")
        st.latex(r"f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x - a)^n")
        st.latex(r"e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}, \quad \sin x = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{(2n+1)!}, \quad \cos x = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!}")
        
    with tab4:
        st.subheader("Persamaan Diferensial Orde Pertama")
        st.latex(r"\text{Linear Orde 1: } \frac{dy}{dx} + P(x)y = Q(x), \quad \mu(x) = e^{\int P(x)\,dx}")
        st.latex(r"\text{Model Logistik: } \frac{dP}{dt} = kP\left(1 - \frac{P}{M}\right) \implies P(t) = \frac{M}{1 + \left(\frac{M - P_0}{P_0}\right)e^{-kt}}")

# ==========================================
# 4. WORKED EXAMPLES
# ==========================================
elif menu == "4. Worked Examples":
    st.title("✍️ Worked Examples (Penyelesaian Bertahap & Verifikasi SymPy)")
    topik_contoh = st.selectbox(
        "Pilih Studi Kasus Contoh Soal:",
        [
            "Contoh 1: Limit Tak Tentu Bentuk 0/0",
            "Contoh 2: Optimasi Luas Maksimum Persegi Panjang dalam Setengah Lingkaran",
            "Contoh 3: Integrasi Parsial & Dekomposisi Pecahan Parsial",
            "Contoh 4: Masalah Nilai Awal (IVP) Persamaan Diferensial"
        ]
    )
    
    x = sp.symbols('x', real=True)
    if "Contoh 1" in topik_contoh:
        st.markdown("**Soal:** Hitung nilai eksak dari $\\lim_{x \\to 0} \\frac{\\sin(3x) - 3x}{x^3}$.")
        st.markdown("""
        **Langkah Penyelesaian Analitis:**
        1. Substitusi langsung menghasilkan bentuk tak tentu $\\frac{0}{0}$.
        2. Terapkan Aturan L'Hôpital secara berulang sebanyak 3 kali:
           - Turunan pertama: $\\lim_{x \\to 0} \\frac{3\\cos(3x) - 3}{3x^2}$ (masih $\\frac{0}{0}$)
           - Turunan kedua: $\\lim_{x \\to 0} \\frac{-9\\sin(3x)}{6x}$ (masih $\\frac{0}{0}$)
           - Turunan ketiga: $\\lim_{x \\to 0} \\frac{-27\\cos(3x)}{6} = -\\frac{27}{6} = -\\frac{9}{2} = -4.5$.
        """)
        expr = (sp.sin(3*x) - 3*x) / x**3
        hasil = sp.limit(expr, x, 0)
        st.success(f"**Verifikasi Komputasi SymPy:** `sp.limit((sin(3*x) - 3*x)/x**3, x, 0)` = **{hasil}** (`{float(hasil)}`)")
        
    elif "Contoh 2" in topik_contoh:
        st.markdown("**Soal:** Tentukan dimensi persegi panjang terbesar yang dapat dibuat di dalam setengah lingkaran bagian atas $y = \\sqrt{16 - x^2}$ dengan alas terletak pada sumbu-$x$.")
        st.markdown("""
        **Langkah Penyelesaian Analitis:**
        1. Misalkan sudut kanan atas berada di $(x, y)$ dengan $0 < x < 4$, sehingga lebar $= 2x$ dan tinggi $= y = \\sqrt{16 - x^2}$.
        2. Fungsi tujuan luas: $L(x) = 2x\\sqrt{16 - x^2}$.
        3. Cari titik kritis $L'(x) = 0$:
           $$L'(x) = 2\\sqrt{16 - x^2} - \\frac{2x^2}{\\sqrt{16 - x^2}} = \\frac{32 - 4x^2}{\\sqrt{16 - x^2}} = 0 \\implies x^2 = 8 \\implies x = 2\\sqrt{2}$$
        4. Luas maksimum: $L(2\\sqrt{2}) = 2(2\\sqrt{2})\\sqrt{16 - 8} = 16$ satuan luas.
        """)
        L = 2 * x * sp.sqrt(16 - x**2)
        kritis = sp.solve(sp.diff(L, x), x)
        x_opt = [k for k in kritis if k > 0][0]
        st.success(f"**Verifikasi SymPy:** Titik kritis positif $x = {x_opt}$, Luas Maksimum = **{L.subs(x, x_opt)}**")
        
    elif "Contoh 3" in topik_contoh:
        st.markdown("**Soal:** Tentukan dekomposisi pecahan parsial dan hasil integral dari $\\int \\frac{5x - 3}{x^2 - 2x - 3}\\,dx$.")
        f_ras = (5*x - 3) / (x**2 - 2*x - 3)
        pecahan = sp.apart(f_ras, x)
        integral_hasil = sp.integrate(pecahan, x)
        st.latex(r"\frac{5x - 3}{(x - 3)(x + 1)} = \frac{3}{x - 3} + \frac{2}{x + 1}")
        st.success(f"**Verifikasi SymPy:** `sp.apart()` $\\rightarrow$ `{pecahan}` | Integral $\\rightarrow$ `{integral_hasil} + C`")
        
    else:
        st.markdown("**Soal:** Selesaikan Masalah Nilai Awal $\\frac{dy}{dx} + 2y = 6$ dengan syarat awal $y(0) = 5$.")
        y = sp.Function('y')
        ode = sp.Eq(y(x).diff(x) + 2*y(x), 6)
        sol = sp.dsolve(ode, y(x), ics={y(0): 5})
        st.latex(r"\mu(x) = e^{\int 2\,dx} = e^{2x} \implies y(x) = 2e^{-2x} + 3")
        st.success(f"**Verifikasi SymPy (`sp.dsolve`):** `{sol}`")

# ==========================================
# 5. FUNCTION EXPLORER
# ==========================================
elif menu == "5. Function Explorer":
    st.title("🔍 Function Explorer (Analisis Simbolik & Grafik Otomatis)")
    st.write("Masukkan sembarang ekspresi fungsi $f(x)$ dalam sintaks Python/SymPy untuk melihat turunan pertama, turunan kedua, integral tak tentu, dan grafiknya secara instan:")
    
    col_in1, col_in2, col_in3 = st.columns([2, 1, 1])
    with col_in1:
        fungsi_str = st.text_input("Masukkan fungsi f(x):", value="x**3 - 3*x + 1")
    with col_in2:
        x_min = st.number_input("Batas bawah x:", value=-3.0)
    with col_in3:
        x_max = st.number_input("Batas atas x:", value=3.0)
        
    x = sp.symbols('x')
    try:
        f_sym = sp.sympify(fungsi_str)
        df1_sym = sp.diff(f_sym, x)
        df2_sym = sp.diff(f_sym, x, 2)
        int_sym = sp.integrate(f_sym, x)
        
        c1, c2, c3 = st.columns(3)
        c1.info(f"**Turunan Pertama $f'(x)$:**\n\n$${sp.latex(df1_sym)}$$")
        c2.info(f"**Turunan Kedua $f''(x)$:**\n\n$${sp.latex(df2_sym)}$$")
        c3.info(f"**Anti-Turunan $\\int f(x)\\,dx$:**\n\n$${sp.latex(int_sym)} + C$$")
        
        f_num = sp.lambdify(x, f_sym, 'numpy')
        df1_num = sp.lambdify(x, df1_sym, 'numpy')
        xs = np.linspace(x_min, x_max, 400)
        ys = np.broadcast_to(f_num(xs), xs.shape)
        dys = np.broadcast_to(df1_num(xs), xs.shape)
        
        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(xs, ys, label=f"f(x) = {fungsi_str}", color="navy", linewidth=2.2)
        ax.plot(xs, dys, label="Turunan Pertama f'(x)", color="crimson", linestyle="--", linewidth=1.8)
        ax.axhline(0, color="black", linewidth=0.8)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.grid(True, linestyle=":", alpha=0.7)
        ax.legend()
        ax.set_title("Grafik Fungsi f(x) dan Turunan Pertamanya f'(x)")
        st.pyplot(fig)
        
        st.markdown("**Interpretasi Matematis:** Titik potong kurva merah putus-putus $f'(x)$ dengan sumbu-$x$ ($f'(x) = 0$) menandai lokasi **titik stasioner** (maksimum lokal, minimum lokal, atau titik belok horizontal) pada kurva biru $f(x)$.")
    except Exception as e:
        st.error(f"Terjadi kesalahan sintaks fungsi: {e}. Gunakan format Python seperti `sin(x)`, `exp(-x**2)`, atau `x**2 - 4`.")

# ==========================================
# 6. INTERACTIVE VISUALIZATION (2D & 3D)
# ==========================================
elif menu == "6. Interactive Visualization":
    st.title("📊 Interactive Visualization (Grafik Interaktif 2D & 3D)")
    mode_viz = st.radio("Pilih Mode Visualisasi:", ["Grafik 2D: Himpunan Garis Singgung", "Grafik 3D: Permukaan Multivariabel z = f(x, y)"], horizontal=True)
    
    if "2D" in mode_viz:
        x0 = st.slider("Geser titik singgung x₀ pada kurva f(x) = sin(x) + 0.5x:", -4.0, 4.0, 1.0, 0.1)
        xs = np.linspace(-5, 5, 400)
        ys = np.sin(xs) + 0.5 * xs
        y0 = np.sin(x0) + 0.5 * x0
        slope = np.cos(x0) + 0.5
        y_tan = y0 + slope * (xs - x0)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=xs, y=ys, mode='lines', name='f(x) = sin(x) + 0.5x', line=dict(color='royalblue', width=3)))
        fig.add_trace(go.Scatter(x=xs, y=y_tan, mode='lines', name=f'Garis Singgung (m = {slope:.2f})', line=dict(color='crimson', dash='dash', width=2)))
        fig.add_trace(go.Scatter(x=[x0], y=[y0], mode='markers', name='Titik Singgung', marker=dict(color='black', size=10)))
        fig.update_layout(title="Eksplorasi Interaktif Garis Singgung Kurva", xaxis_title="x", yaxis_title="y", height=450)
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        permukaan = st.selectbox("Pilih Permukaan 3D:", ["Paraboloid Eliptik: z = x² + y²", "Pelana Kuda (Saddle): z = x² - y²", "Gelombang Radial: z = sin(√(x² + y²))"])
        grid = np.linspace(-4, 4, 80)
        X, Y = np.meshgrid(grid, grid)
        if "x² + y²" in permukaan and "sin" not in permukaan:
            Z = X**2 + Y**2
        elif "x² - y²" in permukaan:
            Z = X**2 - Y**2
        else:
            Z = np.sin(np.sqrt(X**2 + Y**2))
            
        fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
        fig3d.update_layout(title=f"Visualisasi 3D Interaktif: {permukaan}", scene=dict(xaxis_title='X', yaxis_title='Y', zaxis_title='Z'), height=520)
        st.plotly_chart(fig3d, use_container_width=True)

# ==========================================
# 7. CALCULUS SIMULATOR
# ==========================================
elif menu == "7. Calculus Simulator":
    st.title("⚙️ Calculus Simulator (Riemann, Taylor, & Medan Arah ODE)")
    sim_type = st.selectbox("Pilih Simulator:", ["1. Simulator Jumlah Riemann (Integral Tentu)", "2. Simulator Polinomial Maclaurin sin(x)", "3. Simulator Medan Arah & Metode Euler"])
    
    if "Riemann" in sim_type:
        n_partisi = st.slider("Jumlah Partisi Persegi Panjang (n):", 2, 100, 10)
        metode_r = st.radio("Metode Titik Sampel:", ["Riemann Kiri", "Riemann Tengah", "Riemann Kanan"], horizontal=True)
        
        a, b = 0.0, 2.0
        dx = (b - a) / n_partisi
        x_kiri = np.linspace(a, b - dx, n_partisi)
        if metode_r == "Riemann Kiri":
            x_sample = x_kiri
        elif metode_r == "Riemann Kanan":
            x_sample = x_kiri + dx
        else:
            x_sample = x_kiri + dx / 2
            
        y_sample = x_sample**2
        luas_hampiran = np.sum(y_sample * dx)
        luas_eksak = 8.0 / 3.0
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Hampiran Luas Riemann", f"{luas_hampiran:.6f}")
        c2.metric("Luas Eksak ∫₀² x² dx", f"{luas_eksak:.6f}")
        c3.metric("Galat Mutlak", f"{abs(luas_eksak - luas_hampiran):.6f}")
        
        fig, ax = plt.subplots(figsize=(8.5, 4))
        x_kurva = np.linspace(0, 2, 200)
        ax.plot(x_kurva, x_kurva**2, 'navy', linewidth=2, label='$f(x) = x^2$')
        ax.bar(x_kiri, y_sample, width=dx, align='edge', alpha=0.4, color='orange', edgecolor='darkorange', label=f'{metode_r} (n={n_partisi})')
        ax.set_title("Visualisasi Jumlah Riemann menuju Integral Tentu")
        ax.legend()
        ax.grid(True, linestyle=':')
        st.pyplot(fig)
        
    elif "Maclaurin" in sim_type:
        derajat = st.slider("Pilih Derajat Polinomial Maclaurin (n):", 1, 13, 3, step=2)
        xs = np.linspace(-2*np.pi, 2*np.pi, 400)
        y_eksak = np.sin(xs)
        y_taylor = np.zeros_like(xs)
        for k in range((derajat + 1) // 2):
            pangkat = 2 * k + 1
            suku = ((-1)**k) * (xs**pangkat) / np.math.factorial(pangkat)
            y_taylor += suku
            
        fig, ax = plt.subplots(figsize=(8.5, 4))
        ax.plot(xs, y_eksak, 'black', linewidth=2.5, label='Fungsi Asli: sin(x)')
        ax.plot(xs, y_taylor, 'crimson', linestyle='--', linewidth=2, label=f'Polinomial Maclaurin T_{derajat}(x)')
        ax.set_ylim(-2.5, 2.5)
        ax.grid(True, linestyle=':')
        ax.legend()
        ax.set_title(f"Hampiran Deret Maclaurin Derajat {derajat} terhadap sin(x)")
        st.pyplot(fig)
        
    else:
        h_step = st.slider("Ukuran Langkah Metode Euler (h):", 0.05, 0.50, 0.20, 0.05)
        x_grid = np.linspace(-1.0, 1.5, 16)
        y_grid = np.linspace(-0.5, 3.5, 16)
        X, Y = np.meshgrid(x_grid, y_grid)
        DX = np.ones_like(X)
        DY = X + Y
        norm = np.sqrt(DX**2 + DY**2)
        
        # Solusi eksak dy/dx = x + y, y(0) = 1 -> y = 2e^x - x - 1
        x_ex = np.linspace(0, 1.2, 100)
        y_ex = 2 * np.exp(x_ex) - x_ex - 1
        
        # Iterasi Euler
        x_eu = np.arange(0, 1.2 + 1e-9, h_step)
        y_eu = [1.0]
        for i in range(len(x_eu) - 1):
            y_eu.append(y_eu[-1] + h_step * (x_eu[i] + y_eu[-1]))
            
        fig, ax = plt.subplots(figsize=(8.5, 4.2))
        ax.quiver(X, Y, DX/norm, DY/norm, color='gray', alpha=0.6)
        ax.plot(x_ex, y_ex, 'navy', linewidth=2.2, label='Solusi Eksak: $y = 2e^x - x - 1$')
        ax.plot(x_eu, y_eu, 'crimson', marker='o', linestyle='--', label=f'Metode Euler (h = {h_step:.2f})')
        ax.set_ylim(-0.5, 3.5)
        ax.legend()
        ax.set_title("Medan Arah dy/dx = x + y dan Hampiran Metode Euler")
        st.pyplot(fig)

# ==========================================
# 8. PARAMETER EXPLORATION
# ==========================================
elif menu == "8. Parameter Exploration":
    st.title("🎛️ Parameter Exploration (Model Pertumbuhan Logistik)")
    st.write("Eksplorasi pengaruh parameter laju pertumbuhan intrinsik ($k$), daya dukung lingkungan ($M$), dan populasi awal ($P_0$) pada kurva sigmoid logistik:")
    
    c1, c2, c3 = st.columns(3)
    M = c1.slider("Daya Dukung Maksimum (M):", 200, 2000, 1000, 100)
    k = c2.slider("Laju Pertumbuhan (k):", 0.05, 0.80, 0.25, 0.05)
    P0 = c3.slider("Populasi Awal (P₀):", 10, 1500, 80, 10)
    
    t = np.linspace(0, 30, 300)
    A = (M - P0) / P0
    P_t = M / (1 + A * np.exp(-k * t))
    
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(t, P_t, color='forestgreen', linewidth=2.5, label='Populasi P(t)')
    ax.axhline(M, color='crimson', linestyle='--', label=f'Garis Asimtot Daya Dukung M = {M}')
    ax.axhline(M / 2, color='gray', linestyle=':', label=f'Titik Belok Laju Maksimum (M/2 = {M/2:.0f})')
    ax.set_xlabel("Waktu (t)")
    ax.set_ylabel("Populasi P(t)")
    ax.set_title("Dinamika Populasi Logistik Terhadap Perubahan Parameter")
    ax.legend()
    ax.grid(True, linestyle=':', alpha=0.7)
    st.pyplot(fig)

# ==========================================
# 9. NUMERICAL LABORATORY
# ==========================================
elif menu == "9. Numerical Laboratory":
    st.title("🔬 Numerical Laboratory (Komparasi Metode Integrasi & Analisis Galat)")
    st.markdown("Membandingkan akurasi **Aturan Trapesium Komposit** vs **Aturan Simpson 1/3 Komposit** untuk menghampiri integral non-elementer $\\int_{0}^{1} e^{-x^2}\\,dx$:")
    
    eksak_gauss, _ = quad(lambda t: np.exp(-t**2), 0, 1)
    st.info(f"**Nilai Referensi Presisi Tinggi (`scipy.integrate.quad`):** `{eksak_gauss:.12f}`")
    
    rows = []
    for n in [4, 10, 20, 50, 100]:
        xs = np.linspace(0, 1, n + 1)
        ys = np.exp(-xs**2)
        h = 1.0 / n
        
        trap = (h / 2) * (ys[0] + 2 * np.sum(ys[1:-1]) + ys[-1])
        simp = (h / 3) * (ys[0] + 4 * np.sum(ys[1:-1:2]) + 2 * np.sum(ys[2:-2:2]) + ys[-1])
        
        rows.append({
            "Jumlah Subselang (n)": n,
            "Hampiran Trapesium": f"{trap:.10f}",
            "Galat Trapesium": f"{abs(eksak_gauss - trap):.2e}",
            "Hampiran Simpson 1/3": f"{simp:.10f}",
            "Galat Simpson 1/3": f"{abs(eksak_gauss - simp):.2e}"
        })
        
    df_lab = pd.DataFrame(rows)
    st.table(df_lab)
    st.markdown("**Analisis Konvergensi:** Aturan Simpson memiliki orde galat $\\mathcal{O}(h^4)$ sedangkan Trapesium $\\mathcal{O}(h^2)$. Pada $n = 100$, Aturan Simpson sudah mencapai galat $10^{-11}$, jauh lebih akurat dibandingkan Trapesium ($10^{-6}$).")

# ==========================================
# 10. PYTHON CODE
# ==========================================
elif menu == "10. Python Code":
    st.title("💻 Python Code (Repositori Kode Siap Jalankan)")
    st.write("Berikut adalah contoh kerangka kode Python modular yang digunakan di balik kalkulator simbolik dan numerik dalam buku:")
    
    st.code("""
import sympy as sp
import numpy as np

# 1. Komputasi Simbolik (Limit, Turunan, Integral, ODE)
x = sp.symbols('x')
f = sp.exp(-x) * sp.sin(x)

limit_val = sp.limit(f / x, x, 0)
turunan = sp.diff(f, x)
integral_tentu = sp.integrate(f, (x, 0, sp.pi))

print("Limit    :", limit_val)
print("Turunan  :", turunan)
print("Integral :", integral_tentu)
    """, language="python")

# ==========================================
# 11. REAL-LIFE APPLICATIONS
# ==========================================
elif menu == "11. Real-Life Applications":
    st.title("🌍 Real-Life Applications (AI Gradient Descent & Motif Batik Polar)")
    app_choice = st.tabs(["🤖 Gradient Descent dalam Artificial Intelligence", "🎨 Desain Motif Batik Matematika (Kurva Polar)"])
    
    with app_choice[0]:
        st.subheader("Optimasi Fungsi Loss pada Machine Learning")
        lr = st.slider("Learning Rate (α):", 0.05, 0.95, 0.20, 0.05)
        n_iter = st.slider("Jumlah Iterasi:", 5, 30, 12)
        
        # Fungsi Loss L(w) = (w - 3)^2 + 2
        w_vals = [-2.0]
        for _ in range(n_iter):
            grad = 2 * (w_vals[-1] - 3.0)
            w_vals.append(w_vals[-1] - lr * grad)
        w_vals = np.array(w_vals)
        loss_vals = (w_vals - 3.0)**2 + 2.0
        
        w_grid = np.linspace(-3, 9, 200)
        fig, ax = plt.subplots(figsize=(8.5, 3.8))
        ax.plot(w_grid, (w_grid - 3.0)**2 + 2.0, 'navy', label='Fungsi Loss $L(w) = (w - 3)^2 + 2$')
        ax.plot(w_vals, loss_vals, 'ro--', label=f'Jejak Gradient Descent (α = {lr})')
        ax.set_xlabel("Parameter Bobot (w)")
        ax.set_ylabel("Nilai Loss L(w)")
        ax.legend()
        ax.grid(True, linestyle=':')
        st.pyplot(fig)
        st.write(f"Bobot akhir setelah {n_iter} iterasi: **w = {w_vals[-1]:.4f}** (Target optimal global: **w = 3.0000**)")
        
    with app_choice[1]:
        st.subheader("Generator Motif Bunga Batik Polar r(θ) = a + b·cos(k·θ)")
        c1, c2, c3 = st.columns(3)
        a_p = c1.slider("Radius Dasar (a):", 1.0, 5.0, 3.0, 0.5)
        b_p = c2.slider("Amplitudo Kelopak (b):", 0.5, 4.0, 2.0, 0.5)
        k_p = c3.slider("Jumlah Kelopak Simetri (k):", 3, 16, 8, 1)
        
        theta = np.linspace(0, 2 * np.pi, 1000)
        r_polar = a_p + b_p * np.cos(k_p * theta)
        x_batik = r_polar * np.cos(theta)
        y_batik = r_polar * np.sin(theta)
        
        fig_b, ax_b = plt.subplots(figsize=(5, 5))
        ax_b.plot(x_batik, y_batik, color='saddlebrown', linewidth=2)
        ax_b.plot(0.6 * x_batik, 0.6 * y_batik, color='goldenrod', linestyle='--', linewidth=1.5)
        ax_b.fill(x_batik, y_batik, color='wheat', alpha=0.45)
        ax_b.set_aspect('equal')
        ax_b.axis('off')
        ax_b.set_title(f"Motif Batik Polar (k = {k_p} kelopak)")
        st.pyplot(fig_b)

# ==========================================
# 12. PRACTICE AND QUIZ
# ==========================================
elif menu == "12. Practice and Quiz":
    st.title("📝 Practice and Quiz (Evaluasi Mandiri)")
    st.write("Kerjakan kuis interaktif berikut untuk menguji pemahaman konseptual dan komputasional Anda:")
    
    q1 = st.radio("1. Berapakah nilai dari $\\lim_{x \\to 0} \\frac{\\sin(5x)}{x}$?", ["0", "1", "5", "Tak hingga"])
    q2 = st.radio("2. Deret geometri tak hingga $\\sum_{n=0}^{\\infty} ar^n$ bersifat konvergen jika dan hanya jika:", ["|r| < 1", "|r| > 1", "r = 1", "r >= 0"])
    q3 = st.radio("3. Fungsi pustaka SymPy yang digunakan untuk memecah fungsi rasional menjadi pecahan parsial adalah:", ["sp.expand()", "sp.apart()", "sp.factor()", "sp.dsolve()"])
    
    if st.button("Periksa Jawaban Kuis"):
        skor = 0
        if q1 == "5":
            skor += 1
        if q2 == "|r| < 1":
            skor += 1
        if q3 == "sp.apart()":
            skor += 1
            
        st.subheader(f"Skor Anda: {skor} / 3 ({skor/3*100:.0f}%)")
        if skor == 3:
            st.success("Luar biasa! Semua jawaban Anda tepat.")
        else:
            st.warning("Masih ada jawaban yang kurang tepat. Periksa kembali kunci pembahasan berikut:")
            st.markdown("""
            - **Soal 1:** $\\lim_{x \\to 0} \\frac{\\sin(5x)}{x} = 5 \\cdot \\lim_{x \\to 0} \\frac{\\sin(5x)}{5x} = 5(1) = 5$.
            - **Soal 2:** Syarat mutlak kekonvergenan deret geometri adalah $|r| < 1$.
            - **Soal 3:** `sp.apart()` melakukan dekomposisi pecahan parsial (*partial fraction decomposition*).
            """)

# ==========================================
# 13. LEARNING FEEDBACK
# ==========================================
elif menu == "13. Learning Feedback":
    st.title("💬 Learning Feedback (Refleksi & Umpan Balik Pengguna)")
    st.write("Silakan tuliskan kesan, tingkat pemahaman, atau saran pengembangan untuk media pembelajaran *Smart Calculus with Python*:")
    
    nama_user = st.text_input("Nama / NIM:")
    topik_fav = st.selectbox("Topik yang paling menarik bagi Anda:", ["Limit & Kekontinuan", "Optimasi & AI Gradient Descent", "Integral & Volume Benda Putar", "Deret Taylor & Persamaan Diferensial"])
    rating = st.slider("Tingkat kemanfaatan aplikasi sebagai media belajar (1–5):", 1, 5, 5)
    komentar = st.text_area("Catatan / Refleksi Pembelajaran:")
    
    if st.button("Kirim Umpan Balik"):
        if nama_user.strip():
            st.success(f"Terima kasih, **{nama_user}**! Umpan balik Anda untuk topik *{topik_fav}* (Rating: {rating}/5) telah tercatat.")
        else:
            st.error("Mohon isi Nama / NIM terlebih dahulu sebelum mengirim umpan balik.")

# ==========================================
# 14. REFERENCES
# ==========================================
elif menu == "14. References":
    st.title("📖 References (Daftar Pustaka & Sumber Pengembangan)")
    st.markdown("""
    ### Referensi Utama Kalkulus
    1. **Anton, H., Bivens, I., & Davis, S.** (2016). *Calculus: Early Transcendentals* (11th ed.). John Wiley & Sons.
    2. **Stewart, J., Clegg, D., & Watson, S.** (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning.
    3. **Strang, G., & Herman, E.** (2016). *Calculus Volume 1, 2, & 3*. OpenStax, Rice University.
    4. **Thomas, G. B., Weir, M. D., & Hass, J.** (2018). *Thomas' Calculus* (14th ed.). Pearson.
    
    ### Referensi Komputasi & Pustaka Python
    5. **Meurer, A., et al.** (2017). SymPy: symbolic computing in Python. *PeerJ Computer Science*, 3, e103.
    6. **Harris, C. R., et al.** (2020). Array programming with NumPy. *Nature*, 585(7825), 357–362.
    7. **Streamlit Inc.** (2025). *Streamlit Documentation: Interactive Data & Math Apps*. https://docs.streamlit.io
    """)

# ==========================================
# 15. ABOUT DEVELOPER
# ==========================================
elif menu == "15. About Developer":
    st.title("👨‍🎓 About Developer")
    st.markdown("""
    ### Profil Pengembang Media Pembelajaran
    - **Nama Mahasiswa:** [Shalom Kareena Revi]
    - **NIM:** [202024005]
    - **Program Studi:** S1 Pendidikan Matematika
    - **Fakultas:** Fakultas Keguruan dan Ilmu Pendidikan (FKIP)
    - **Institusi:** Universitas Kristen Satya Wacana (UKSW), Salatiga
    - **Judul Proyek:** *Smart Calculus with Python: From Mathematical Theory to Coding, Visualization, and Interactive Learning*
    
    ---
    **Catatan Transparansi Pengembangan:**
    Aplikasi dashboard dan buku ajar ini dikembangkan dengan memadukan penalaran matematis analitis, 
    komputasi simbolik/numerik Python (`SymPy`, `NumPy`, `SciPy`, `Matplotlib`, `Plotly`, `Streamlit`), 
    serta pemanfaatan kecerdasan buatan (AI) sebagai mitra eksplorasi kode dan perancangan pedagogis.
    """)
