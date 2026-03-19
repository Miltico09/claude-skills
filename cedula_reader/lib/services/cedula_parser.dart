import '../models/cedula_model.dart';

class CedulaParser {
  /// Parsea el contenido PDF417 de una cédula colombiana.
  ///
  /// Formato típico (delimitador `<`):
  ///   GARCIA PEREZ<JUAN CARLOS<1023456789<19900515<M<O+<20100301<
  ///
  /// También soporta `;`, `,`, `|` como delimitadores alternativos.
  static CedulaModel? parse(String raw) {
    if (raw.trim().isEmpty) return null;

    final delimiter = _detectDelimiter(raw);
    if (delimiter == null) return null;

    final parts = raw.split(delimiter).map((p) => p.trim()).toList();

    // Necesitamos al menos 7 campos
    if (parts.length < 7) return null;

    return CedulaModel(
      apellidos: _capitalize(parts[0]),
      nombres: _capitalize(parts[1]),
      numeroCedula: parts[2],
      fechaNacimiento: _formatDate(parts[3]),
      sexo: _formatSexo(parts[4]),
      tipoSangre: parts[5].toUpperCase(),
      fechaExpedicion: _formatDate(parts[6]),
      rawData: raw,
    );
  }

  static String? _detectDelimiter(String raw) {
    for (final d in ['<', ';', ',', '|']) {
      if (raw.contains(d)) return d;
    }
    return null;
  }

  /// Convierte `19900515` → `15/05/1990`
  static String _formatDate(String raw) {
    if (raw.length == 8) {
      final y = raw.substring(0, 4);
      final m = raw.substring(4, 6);
      final d = raw.substring(6, 8);
      return '$d/$m/$y';
    }
    return raw;
  }

  static String _formatSexo(String raw) {
    switch (raw.toUpperCase()) {
      case 'M':
        return 'Masculino';
      case 'F':
        return 'Femenino';
      default:
        return raw;
    }
  }

  static String _capitalize(String s) {
    if (s.isEmpty) return s;
    return s.split(' ').map((w) {
      if (w.isEmpty) return w;
      return w[0].toUpperCase() + w.substring(1).toLowerCase();
    }).join(' ');
  }
}
