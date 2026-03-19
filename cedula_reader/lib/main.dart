import 'package:flutter/material.dart';
import 'screens/scanner_screen.dart';

void main() {
  runApp(const CedulaReaderApp());
}

class CedulaReaderApp extends StatelessWidget {
  const CedulaReaderApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Lector Cédula CO',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF003087), // Azul institucional colombiano
          brightness: Brightness.light,
        ),
        useMaterial3: true,
      ),
      home: const ScannerScreen(),
    );
  }
}
