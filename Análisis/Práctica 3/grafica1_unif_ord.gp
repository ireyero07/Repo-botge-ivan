set terminal pngcairo size 1000,600 enhanced font 'Arial,12'
set output 'grafica1_unif_ord.png'

set title "Busqueda en Diccionario Ordenado - Generador Uniforme"
set xlabel "Tamano del diccionario (N)"
set ylabel "Tiempo medio por busqueda (s)"
set grid
set key top left

# Definicion de funciones teoricas para el ajuste
f_lin(x) = a1 * x + b1
f_auto(x) = a2 * x + b2
f_bin(x) = c1 * (log(x)/log(2)) + d1

# Ajuste por minimos cuadrados (using 1:2 -> X=size, Y=time)
fit f_lin(x)  "unif_ord_lin.txt"  using 1:2 via a1, b1
fit f_auto(x) "unif_ord_auto.txt" using 1:2 via a2, b2
fit f_bin(x)  "unif_ord_bin.txt"  using 1:2 via c1, d1

# Dibujo de puntos experimentales y curvas ajustadas
plot "unif_ord_lin.txt"  using 1:2 with points pt 7 ps 1.2 lc rgb "red"   title "Lineal (datos)", \
     f_lin(x)            with lines  lw 2   lc rgb "red"   title sprintf("Ajuste Lineal: %.2e*N + %.2e", a1, b1), \
     "unif_ord_auto.txt" using 1:2 with points pt 5 ps 1.2 lc rgb "blue"  title "Autoorganizada (datos)", \
     f_auto(x)           with lines  lw 2 dt 2 lc rgb "blue" title sprintf("Ajuste Auto: %.2e*N + %.2e", a2, b2), \
     "unif_ord_bin.txt"  using 1:2 with points pt 9 ps 1.2 lc rgb "green" title "Binaria (datos)", \
     f_bin(x)            with lines  lw 2   lc rgb "green" title sprintf("Ajuste Binaria: %.2e*log2(N) + %.2e", c1, d1)