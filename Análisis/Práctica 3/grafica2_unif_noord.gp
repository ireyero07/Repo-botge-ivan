set terminal pngcairo size 1000,600 enhanced font 'Arial,12'
set output 'grafica2_unif_noord.png'

set title "Busqueda en Diccionario No Ordenado - Generador Uniforme"
set xlabel "Tamano del diccionario (N)"
set ylabel "Tiempo medio por busqueda (s)"
set grid
set key top left

f_lin(x) = a1 * x + b1
f_auto(x) = a2 * x + b2

fit f_lin(x)  "unif_noord_lin.txt"  using 1:2 via a1, b1
fit f_auto(x) "unif_noord_auto.txt" using 1:2 via a2, b2

plot "unif_noord_lin.txt"  using 1:2 with points pt 7 ps 1.2 lc rgb "red"  title "Lineal (datos)", \
     f_lin(x)              with lines  lw 2   lc rgb "red"  title sprintf("Ajuste Lineal: %.2e*N + %.2e", a1, b1), \
     "unif_noord_auto.txt" using 1:2 with points pt 5 ps 1.2 lc rgb "blue" title "Autoorganizada (datos)", \
     f_auto(x)             with lines  lw 2 dt 2 lc rgb "blue" title sprintf("Ajuste Auto: %.2e*N + %.2e", a2, b2)