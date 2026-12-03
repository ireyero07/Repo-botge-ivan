#include "search.h"
#include <stdlib.h>
#include <stdio.h>

PDICT init_dictionary(int size, char order)
{
    PDICT p;

    if (size <= 0 || (order != SORTED && order != NOT_SORTED))
    {
        return NULL;
    }

    p = (PDICT)malloc(sizeof(DICT));
    if (!p)
    {
        return NULL;
    }

    p->table = (int *)malloc(size * sizeof(int));
    if (!p->table)
    {
        free(p);
        return NULL;
    }

    p->size = size;
    p->n_data = 0;
    p->order = order;

    return p;
}
void free_dictionary(PDICT pdict)
{
    if (!pdict)
    {
        return;
    }

    free(pdict->table);
    free(pdict);
    return;
}

int insert_dictionary(PDICT dict, int key)
{
    int j, n = 0;
    if (!dict || dict->n_data >= dict->size)
    {
        return ERR;
    }

    if (dict->order == NOT_SORTED)
    {
        dict->table[dict->n_data] = key;
        dict->n_data++;
    }
    else
    {
        j = dict->n_data - 1;
        while (j >= 0 && dict->table[j] > key)
        {
            dict->table[j + 1] = dict->table[j];
            j--;
            n++;
        }
        dict->table[j + 1] = key;
        dict->n_data++;
    }

    return n;
}

int massive_insertion_dictionary(PDICT pdict, int *keys, int n_keys)
{
    int i, n = 0;
    if (!pdict || !keys || n_keys < 1 || pdict->n_data >= pdict->size)
    {
        return ERR;
    }

    for (i = 0; i < n_keys; i++)
    {
        n += insert_dictionary(pdict, keys[i]);
    }

    return n;
}
int search_dictionary(PDICT pdict, int key, int *ppos, pfunc_search method)
{
    int n = 0;
    if (!pdict || !ppos || !method || pdict->n_data < 1)
    {
        return ERR;
    }

    n += method(pdict->table, 0, pdict->n_data-1, key, ppos);

    return n;
}

int bin_search(int *table, int F, int L, int key, int *ppos)
{
    int mid = 0, op = 0;
    if (!table || !ppos)
    {
        return ERR;
    }

    if (F > L)
    {
        *ppos = NOT_FOUND;
        return 1;
    }

    mid = F + (L - F) / 2;
    op ++;

    if (table[mid] == key)
    {
        *ppos = mid;
        return op;
    }
    else if (table[mid] > key)
    {

        return op + bin_search(table, F, mid - 1, key, ppos);
    }
    else
    {

        return op + bin_search(table, mid + 1, L, key, ppos);
    }
}
int lin_search(int *table, int F, int L, int key, int *ppos)
{
    int i, op = 0;
    if (!table || !ppos || F > L)
    {
        return ERR;
    }

    for (i = F; i <= L; i++)
    {
        op++;
        if (table[i] == key)
        {
            *ppos = i;
            return op;
        }
    }

    *ppos = ERR;
    return op;
}
int lin_auto_search(int *table, int F, int L, int key, int *ppos)
{
    int i, op = 0, temp;
    if (!table || !ppos || F > L)
    {
        return ERR;
    }

    for (i = F; i <= L; i++)
    {
        op++;
        if (table[i] == key)
        {
            if (i > F)
            {
                temp = table[i];
                table[i] = table[i - 1];
                table[i - 1] = temp;
                *ppos = i - 1;
            }
            else
            {
                *ppos = i;
            }
            return op;
        }
    }

    *ppos = ERR;
    return op;
}