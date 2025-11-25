package com.example.mycatalog;

import android.graphics.Color;
import android.os.Bundle;
import android.widget.ImageView;

import androidx.appcompat.app.AppCompatActivity;

import com.bumptech.glide.Glide;
import com.bumptech.glide.load.resource.bitmap.RoundedCorners;

import jp.wasabeef.glide.transformations.CropCircleWithBorderTransformation;

/**
 * Actividad que muestra los detalles de un elemento, incluyendo una imagen con efectos de estilo.
 *
 * Objetivo didáctico:
 * - Ver cómo se carga una imagen con Glide.
 * - Aplicar transformaciones visuales (esquinas redondeadas, círculo con borde, etc.).
 */
public class DetailActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Llamamos primero al onCreate de la superclase para que Android
        // haga la inicialización estándar de la Activity.
        super.onCreate(savedInstanceState);

        // Vinculamos esta Activity con su layout XML (activity_detail.xml).
        setContentView(R.layout.activity_detail);

        // Obtenemos una referencia al ImageView definido en el layout.
        ImageView imageView = findViewById(R.id.image_1);

        // Cargar una imagen con Glide y aplicarle transformaciones.
        //
        // Glide.with(this): le damos el contexto (esta Activity).
        // .load(...): indica qué imagen queremos cargar (un recurso drawable en este caso).
        // .transform(...): lista de transformaciones que se aplican a la imagen.
        // .into(imageView): indica en qué ImageView mostrar la imagen final.
        Glide.with(this)
                .load(R.drawable.tigrito) // Imagen almacenada en res/drawable
                .transform(
                        new RoundedCorners(50), // Esquinas redondeadas con radio 50 píxeles
                        new CropCircleWithBorderTransformation(5, Color.GREEN) // Círculo con borde verde
                )
                .into(imageView); // Muestra la imagen procesada en el ImageView
    }
}
