package com.example.mycatalog;

import android.os.Bundle;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;

/**
 * Fragment que muestra la pantalla de detalle.
 *
 * Idea para el alumnado:
 * - Este fragment se carga, por ejemplo, cuando navegamos desde el CatalogFragment
 *   usando el Navigation Component.
 */
public class DetailFragment extends Fragment {

    // Constructor vacío obligatorio para que Android pueda crear el fragment cuando lo necesite.
    public DetailFragment() {
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater,
                             @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {

        // Aquí "inflamos" el layout XML y lo convertimos en una jerarquía de Views.
        // R.layout.fragment_detail es el fichero de diseño que habéis creado en res/layout.
        //
        // inflater: se encarga de leer el XML y crear los objetos View.
        // container: es el contenedor en el que el fragment se colocará (normalmente el NavHostFragment).
        // savedInstanceState: datos guardados si el fragment se recrea (no lo usamos en este ejemplo).
        return inflater.inflate(R.layout.fragment_detail, container, false);
    }
}
