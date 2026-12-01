import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/material.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'core/theme/app_theme.dart';
import 'features/splash/presentation/splash_screen.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await dotenv.load(fileName: 'assets/app_config.env');
  runApp(const ProviderScope(child: MediMartApp()));
}
class MediMartApp extends StatelessWidget {
  const MediMartApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'MediMart AI',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.lightTheme,
      builder: (context, child) {
        if (!kIsWeb) return child!;
        return Scaffold(
          backgroundColor: const Color(0xFF94A3B8),
          body: Center(
            child: Container(
              width: 360,
              height: 800,
              clipBehavior: Clip.antiAlias,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(36),
                border: Border.all(color: const Color(0xFF0F172A), width: 8),
                boxShadow: const [
                  BoxShadow(color: Colors.black38, blurRadius: 32, offset: Offset(0, 16)),
                ],
              ),
              child: child,
            ),
          ),
        );
      },
    
    );
  }
}