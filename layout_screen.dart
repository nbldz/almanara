import 'package:flutter/material.dart';
import 'screens/home_screen.dart';
import 'screens/lab_screen.dart';
import 'screens/library_screen.dart';
import 'screens/chat_screen.dart';

class MainLayout extends StatefulWidget {
  const MainLayout({super.key});

  @override
  State<MainLayout> createState() => _MainLayoutState();
}

class _MainLayoutState extends State<MainLayout> {
  int _currentIndex = 0;

  // The 4 Main Modules
  final List<Widget> _screens = [
    const HomeScreen(),      // Dashboard
    const LabScreen(),       // Simulation
    const LibraryScreen(),   // Reading
    const ChatScreen(),      // AI Debate
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: IndexedStack(
        index: _currentIndex,
        children: _screens,
      ),
      bottomNavigationBar: Container(
        decoration: const BoxDecoration(
          border: Border(top: BorderSide(color: Colors.white10, width: 0.5)),
        ),
        child: NavigationBar(
          selectedIndex: _currentIndex,
          onDestinationSelected: (index) => setState(() => _currentIndex = index),
          backgroundColor: const Color(0xFF080F1A),
          indicatorColor: Colors.cyan.withOpacity(0.2),
          destinations: const [
            NavigationDestination(
              icon: Icon(Icons.dashboard_outlined),
              selectedIcon: Icon(Icons.dashboard, color: Colors.cyanAccent),
              label: 'الرئيسية',
            ),
            NavigationDestination(
              icon: Icon(Icons.science_outlined),
              selectedIcon: Icon(Icons.science, color: Colors.cyanAccent),
              label: 'المختبر',
            ),
            NavigationDestination(
              icon: Icon(Icons.menu_book_outlined),
              selectedIcon: Icon(Icons.menu_book, color: Colors.cyanAccent),
              label: 'المكتبة',
            ),
            NavigationDestination(
              icon: Icon(Icons.record_voice_over_outlined),
              selectedIcon: Icon(Icons.record_voice_over, color: Colors.cyanAccent),
              label: 'المجلس',
            ),
          ],
        ),
      ),
    );
  }
}