import 'package:flutter/material.dart';

class AppColors {
  static const emerald950 = Color(0xFF022C22);
  static const emerald900 = Color(0xFF064E3B);
  static const emerald800 = Color(0xFF065F46);
  static const emerald700 = Color(0xFF047857);
  static const emerald600 = Color(0xFF059669);
  static const emerald500 = Color(0xFF10B981);
  static const emerald100 = Color(0xFFD1FAE5);
  static const emerald50 = Color(0xFFECFDF5);

  static const slate950 = Color(0xFF020617);
  static const slate900 = Color(0xFF0F172A);
  static const slate800 = Color(0xFF1E293B);
  static const slate600 = Color(0xFF475569);
  static const slate500 = Color(0xFF64748B);
  static const slate200 = Color(0xFFE2E8F0);
  static const slate100 = Color(0xFFF1F5F9);
  static const slate50 = Color(0xFFF8FAFC);

  static const amber600 = Color(0xFFD97706);
  static const amber500 = Color(0xFFF59E0B);
  static const amber400 = Color(0xFFFBBF24);
  static const amber100 = Color(0xFFFEF3C7);
  static const amber50 = Color(0xFFFFFBEB);

  static const rose700 = Color(0xFFBE123C);
  static const rose600 = Color(0xFFE11D48);
  static const rose100 = Color(0xFFFFE4E6);
  static const rose50 = Color(0xFFFFF1F2);

  static const indigo700 = Color(0xFF4338CA);
  static const indigo600 = Color(0xFF4F46E5);
  static const indigo100 = Color(0xFFE0E7FF);
  static const indigo50 = Color(0xFFEEF2FF);
}

class AppTheme {
  static ThemeData get lightTheme => ThemeData(
        useMaterial3: true,
        scaffoldBackgroundColor: AppColors.slate50,
        colorScheme: ColorScheme.fromSeed(
          seedColor: AppColors.emerald600,
          primary: AppColors.emerald600,
          secondary: AppColors.amber500,
          error: AppColors.rose600,
        ),
        cardTheme: CardThemeData(
          color: Colors.white,
          elevation: 0,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
            side: const BorderSide(color: AppColors.slate200),
          ),
        ),
      );
}