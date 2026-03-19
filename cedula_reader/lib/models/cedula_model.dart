class CedulaModel {
  final String apellidos;
  final String nombres;
  final String numeroCedula;
  final String fechaNacimiento;
  final String sexo;
  final String tipoSangre;
  final String fechaExpedicion;
  final String rawData;

  const CedulaModel({
    required this.apellidos,
    required this.nombres,
    required this.numeroCedula,
    required this.fechaNacimiento,
    required this.sexo,
    required this.tipoSangre,
    required this.fechaExpedicion,
    required this.rawData,
  });

  bool get esValida =>
      numeroCedula.isNotEmpty &&
      nombres.isNotEmpty &&
      apellidos.isNotEmpty;

  @override
  String toString() =>
      '$nombres $apellidos — CC $numeroCedula';
}
