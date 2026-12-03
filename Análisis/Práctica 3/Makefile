CC = cc -std=c99 -Wall -Wextra
#CFLAGS = -O3
LDLIBS = -lm

PROGRAMS = exercise1 \
           exercise2 \
           exercise3

all: $(PROGRAMS)

permutations.o: permutations.c permutations.h
	$(CC) $(CFLAGS) -c permutations.c

search.o: search.c search.h permutations.h
	$(CC) $(CFLAGS) -c search.c

gen.o: gen.c gen.h
	$(CC) $(CFLAGS) -c gen.c

times.o: times.c times.h search.h permutations.h
	$(CC) $(CFLAGS) -c times.c

exercise1: exercise1.c search.o permutations.o gen.o
	$(CC) $(CFLAGS) -o $@ exercise1.c search.o permutations.o gen.o $(LDLIBS)

exercise2: exercise2.c search.o permutations.o gen.o
	$(CC) $(CFLAGS) -o $@ exercise2.c search.o permutations.o gen.o $(LDLIBS)

exercise3: exercise3.c times.o search.o permutations.o gen.o
	$(CC) $(CFLAGS) -o $@ exercise3.c times.o search.o permutations.o gen.o $(LDLIBS)

apartado4: exercise1
	./exercise1 --keys 10000 --max 100 --generator uniform | sort -n | uniq -c | awk '{print $$2, $$1}' > hist_uniform.txt
	./exercise1 --keys 10000 --max 100 --generator potential | sort -n | uniq -c | awk '{print $$2, $$1}' > hist_potential.txt
	./exercise1 --keys 10000 --max 100 --generator gaussian | sort -n | uniq -c | awk '{print $$2, $$1}' > hist_gaussian.txt
	gnuplot plot_apartado4.gp

apartado5: datos_apartado5 graficas_apartado5

datos_apartado5: exercise3
	# 1. Generador Uniforme - Ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator uniform --order sorted --method linear --output unif_ord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator uniform --order sorted --method binary --output unif_ord_bin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator uniform --order sorted --method auto --output unif_ord_auto.txt
	# 2. Generador Uniforme - No ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator uniform --order unsorted --method linear --output unif_noord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator uniform --order unsorted --method auto --output unif_noord_auto.txt

	# 3. Generador Potencial - Ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator potential --order sorted --method linear --output pot_ord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator potential --order sorted --method binary --output pot_ord_bin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator potential --order sorted --method auto --output pot_ord_auto.txt
	# 4. Generador Potencial - No ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator potential --order unsorted --method linear --output pot_noord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator potential --order unsorted --method auto --output pot_noord_auto.txt

	# 5. Generador Gaussiano - Ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator gaussian --order sorted --method linear --output gauss_ord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator gaussian --order sorted --method binary --output gauss_ord_bin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator gaussian --order sorted --method auto --output gauss_ord_auto.txt
	# 6. Generador Gaussiano - No ordenado
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator gaussian --order unsorted --method linear --output gauss_noord_lin.txt
	./exercise3 --min-size 1000 --max-size 10000 --size_incr 1000 --n_perms 100 --n_keys 10000 --generator gaussian --order unsorted --method auto --output gauss_noord_auto.txt

graficas_apartado5:
	gnuplot grafica1_unif_ord.gp
	gnuplot grafica2_unif_noord.gp
	gnuplot grafica3_pot_ord.gp
	gnuplot grafica4_pot_noord.gp
	gnuplot grafica5_gauss_ord.gp
	gnuplot grafica6_gauss_noord.gp

clean:
	rm -f *.o $(PROGRAMS)
