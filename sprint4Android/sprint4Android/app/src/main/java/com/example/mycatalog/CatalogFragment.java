package com.example.mycatalog;

import android.content.Intent;
import android.os.Bundle;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import androidx.navigation.Navigation;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;

/**
 * Fragmento que representa el catálogo.
 *
 * En este ejemplo:
 * - Un botón abre una Activity de detalle (DetailActivity).
 * - Otro botón navega a un DetailFragment usando Navigation Component.
 */
public class CatalogFragment extends Fragment {

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater,
                             @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {

        // Inflamos el layout que define la interfaz de este fragmento.
        View view = inflater.inflate(R.layout.fragment_catalog, container, false);

        // Referencias a los botones definidos en el layout del fragment.
        Button buttonActivity = view.findViewById(R.id.button_detail_fragment);
        Button buttonFragment = view.findViewById(R.id.button_detail_fragment2);

        // 1) Abrir una Activity de detalle desde el fragment (DetailActivity).
        buttonActivity.setOnClickListener(v -> {
            // requireContext() nos da un contexto válido asociado al fragment.
            Intent intent = new Intent(requireContext(), DetailActivity.class);
            startActivity(intent);
        });
/* IMPORTANTE (solo a modo informativo para entender el comportamiento).

   Cuando navegamos desde CatalogFragment hacia DetailFragment usando una acción
   del Navigation Component, el sistema entiende que estamos entrando en una
   “pantalla hija” que depende de la sección Catálogo y la deja activada.

   Por eso la barra inferior sigue mostrando seleccionada la pestaña “Detalle”,
   cuando pulsamos en "Catálogo".

   Si pulsamos de nuevo en el icono “Catálogo” del menú inferior, la navegación
   NO vuelve automáticamente a CatalogFragment, porque para Android seguimos
   dentro de esa misma sección (Catalog → Detail).

   Esto ocurre porque no es habitual que un mismo fragment sea accesible a la vez
   desde un botón interno y desde un elemento del menú inferior.

   Para que el botón del menú nos devuelva realmente al fragmento de catálogo,
   tendríamos que obtener el NavController y ejecutar manualmente un
   navController.popBackStack(R.id.catalog, false).
*/

        // 2) Navegar a otro fragment (DetailFragment) usando el Navigation Component.
        buttonFragment.setOnClickListener(v -> {
            // Buscamos el NavController asociado a la vista y ejecutamos la acción definida
            // en el gráfico de navegación (nav_graph.xml).
            //
            // IMPORTANTE:
            // - R.id.action_catalog_to_detail debe estar definido en nav_graph.xml
            //   como una acción desde CatalogFragment hacia DetailFragment.
            Navigation.findNavController(view).navigate(R.id.action_catalog_to_detail);
        });

        // Devolvemos la vista raíz del fragmento.
        return view;
    }
}
