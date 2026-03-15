import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'layout_screen.dart'; // We will create this next

void main() {
  runApp(const AlManaraApp());
}

class AlManaraApp extends StatelessWidget {
  const AlManaraApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'المنارة العلمية',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        primaryColor: const Color(0xFF00E5FF), // Cyan Accent
        scaffoldBackgroundColor: const Color(0xFF050B14), // Deep Space Blue
        cardColor: const Color(0xFF121A26),
        fontFamily: GoogleFonts.ibmPlexSansArabic().fontFamily,
        useMaterial3: true,
        colorScheme: ColorScheme.dark(
          primary: const Color(0xFF00E5FF),
          secondary: const Color(0xFFFFD740), // Amber
          surface: const Color(0xFF121A26),
        ),
      ),
      home: const MainLayout(), // The Navigation Shell
      locale: const Locale('ar'), // Force RTL
    );
  }
}