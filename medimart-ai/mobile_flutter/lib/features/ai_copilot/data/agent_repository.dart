import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../../core/network/dio_client.dart';

final agentRepositoryProvider = Provider<AgentRepository>((ref) {
  return AgentRepository(ref.watch(dioProvider));
});

class CopilotResponse {
  final String reply;
  final List> actionCards;

  CopilotResponse({required this.reply, required this.actionCards});

  factory CopilotResponse.fromJson(Map<String, dynamic> json) {
    return CopilotResponse(
      reply: json['reply'] as String? ?? '',
      actionCards: List>.from(json['action_cards'] ?? []),
    );
  }
}

class AgentRepository {
  final Dio _dio;
  AgentRepository(this._dio);

  Future<CopilotResponse> sendMessage({
    required String threadId,
    required String martName,
    required String message,
  }) async {
    final res = await _dio.post('/agent/chat', data: {
      'thread_id': threadId,
      'mart_name': martName,
      'message': message,
    });
    return CopilotResponse.fromJson(res.data);
  }

  Future<List<String>> scanPrescriptionImage(String filePath) async {
    final formData = FormData.fromMap({
      'file': await MultipartFile.fromFile(filePath, filename: 'rx_scan.jpg'),
    });
    final res = await _dio.post('/agent/vision/scan-rx', data: formData);
    return List<String>.from(res.data['matched_product_ids'] ?? []);
  }
}