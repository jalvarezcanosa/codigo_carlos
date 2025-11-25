package com.example.mycatalog;

import android.os.Bundle;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;

/**
 * Fragment sencillo que muestra información "Acerca de" la aplicación.
 *
 * Idea para el alumnado:
 * - Un Fragment es como una "mini-pantalla" reutilizable dentro de una Activity.
 */
public class AboutFragment extends Fragment {

    // Constructor vacío obligatorio para que Android pueda recrear el fragment si hace falta.
    public AboutFragment() {
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater,
                             @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {

        // Inflamos el layout que define la interfaz de este fragment.
        // Es el equivalente a setContentView(...) en una Activity.
        return inflater.inflate(R.layout.fragment_about, container, false);
    }
}
