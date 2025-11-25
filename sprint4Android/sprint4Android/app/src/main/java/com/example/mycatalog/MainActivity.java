package com.example.mycatalog;

import android.os.Bundle;

import androidx.appcompat.app.AppCompatActivity;
import androidx.navigation.fragment.NavHostFragment;
import androidx.navigation.ui.NavigationUI;

import com.google.android.material.bottomnavigation.BottomNavigationView;

/**
 * Actividad principal de la aplicación.
 *
 * Actúa como contenedor de fragments y gestiona la navegación usando:
 * - Un NavHostFragment (donde se muestran los fragments).
 * - Una BottomNavigationView (barra de navegación inferior).
 */
public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Inicialización básica de la Activity.
        super.onCreate(savedInstanceState);

        // Asocia esta Activity con su layout principal (activity_main.xml).
        // Ese layout debe tener:
        // - Un NavHostFragment con id nav_hostfragment.
        // - Una BottomNavigationView con id bottomNavigationView.
        setContentView(R.layout.activity_main);

        // Configuramos el sistema de navegación de la app.
        setupNavegacion();
    }

    /**
     * Configura el Navigation Component junto con la barra de navegación inferior.
     */
    private void setupNavegacion() {
        // 1) Obtenemos la referencia a la BottomNavigationView del layout.
        BottomNavigationView bottomNavigationView = findViewById(R.id.bottomNavigationView);

        // 2) Obtenemos el NavHostFragment definido en activity_main.xml.
        //    Este fragment especial se encarga de gestionar qué fragment se muestra en cada momento.
        NavHostFragment navHostFragment =
                (NavHostFragment) getSupportFragmentManager().findFragmentById(R.id.nav_hostfragment);

        // 3) Enlazamos la BottomNavigationView con el NavController del NavHostFragment.
        //
        // A partir de aquí:
        // - Pulsar en cada ítem de la barra llamará a las acciones de navegación correspondientes
        //   definidas en nav_graph.xml.
        NavigationUI.setupWithNavController(
                bottomNavigationView,
                navHostFragment.getNavController()
        );
    }
}
