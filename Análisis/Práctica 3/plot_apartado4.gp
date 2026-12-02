set terminal pngcairo size 1000,600 enhanced font 'Arial,12'
set output 'grafica_apartado4_generadores.png'

set title "Comparativa de distribuciones de claves (10000 claves en [1, 100])"
set xlabel "Valor de la clave"
set ylabel "Frecuencia de aparicion"
set grid
set key top right

plot "hist_uniform.txt" using 1:2 with lines lw 2 title "Uniforme", \
     "hist_potential.txt" using 1:2 with lines lw 2 title "Potencial (alpha = 1.5)", \
     "hist_gaussian.txt" using 1:2 with lines lw 2 title "Gaussiana"