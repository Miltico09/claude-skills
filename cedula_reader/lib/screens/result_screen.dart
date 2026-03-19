import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../models/cedula_model.dart';

class ResultScreen extends StatelessWidget {
  final CedulaModel cedula;

  const ResultScreen({super.key, required this.cedula});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Datos de la Cédula'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _InfoCard(cedula: cedula),
            const SizedBox(height: 16),
            _CopyButton(numero: cedula.numeroCedula),
            const SizedBox(height: 16),
            _RawDataExpansion(raw: cedula.rawData),
            const SizedBox(height: 24),
            OutlinedButton.icon(
              icon: const Icon(Icons.qr_code_scanner),
              label: const Text('Escanear otra cédula'),
              onPressed: () => Navigator.pop(context),
            ),
          ],
        ),
      ),
    );
  }
}

class _InfoCard extends StatelessWidget {
  final CedulaModel cedula;
  const _InfoCard({required this.cedula});

  @override
  Widget build(BuildContext context) {
    final fields = [
      ('Apellidos', cedula.apellidos),
      ('Nombres', cedula.nombres),
      ('N° Cédula', cedula.numeroCedula),
      ('Fecha de nacimiento', cedula.fechaNacimiento),
      ('Sexo', cedula.sexo),
      ('Tipo de sangre', cedula.tipoSangre),
      ('Fecha de expedición', cedula.fechaExpedicion),
    ];

    return Card(
      elevation: 2,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Icon(Icons.badge, color: Theme.of(context).colorScheme.primary),
                const SizedBox(width: 8),
                Text(
                  'Información Personal',
                  style: Theme.of(context).textTheme.titleMedium?.copyWith(
                        fontWeight: FontWeight.bold,
                      ),
                ),
              ],
            ),
            const Divider(height: 20),
            ...fields.map(
              (f) => Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    SizedBox(
                      width: 160,
                      child: Text(
                        f.$1,
                        style: const TextStyle(
                          color: Colors.grey,
                          fontSize: 13,
                        ),
                      ),
                    ),
                    Expanded(
                      child: Text(
                        f.$2,
                        style: const TextStyle(fontWeight: FontWeight.w600),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _CopyButton extends StatelessWidget {
  final String numero;
  const _CopyButton({required this.numero});

  @override
  Widget build(BuildContext context) {
    return FilledButton.icon(
      icon: const Icon(Icons.copy),
      label: Text('Copiar N° $numero'),
      onPressed: () {
        Clipboard.setData(ClipboardData(text: numero));
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Número copiado al portapapeles'),
            duration: Duration(seconds: 2),
          ),
        );
      },
    );
  }
}

class _RawDataExpansion extends StatelessWidget {
  final String raw;
  const _RawDataExpansion({required this.raw});

  @override
  Widget build(BuildContext context) {
    return ExpansionTile(
      tilePadding: EdgeInsets.zero,
      title: const Text(
        'Datos crudos del código',
        style: TextStyle(fontSize: 13, color: Colors.grey),
      ),
      children: [
        Container(
          width: double.infinity,
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: Colors.grey.shade100,
            borderRadius: BorderRadius.circular(8),
          ),
          child: SelectableText(
            raw,
            style: const TextStyle(fontFamily: 'monospace', fontSize: 12),
          ),
        ),
      ],
    );
  }
}
