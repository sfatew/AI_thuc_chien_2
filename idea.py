from openai import OpenAI

# --- Cấu hình ---
# Thay <your_api_key> bằng API key của bạn
client = OpenAI(
  api_key="sk-lf5B4qMues54SaP4etI4KQ",
  base_url="https://api.thucchien.ai"
)

# --- Thực thi ---
response = client.chat.completions.create(
  model="gemini-2.5-pro", # Chọn model bạn muốn
  messages=[
      {
          "role": "user",
          "content": """
          **Yêu cầu**: 
          Chủ đề: Cảnh báo về vấn nạn lừa đảo trực tuyến.
          Đối tượng: Học sinh THCS & THPT trên toàn quốc.
          **Nội dung**:
          - Thực trạng: Trong bối cảnh chuyển đổi số và bùng nổ Internet, tình trạng lừa đảo trực tuyến (như lừa tiền qua mạng, giả danh người thân, đánh cắp thông tin cá nhân, dụ dỗ nạp thẻ game...) ngày càng gia tăng, đặc biệt nhắm vào học sinh, những người còn thiếu kinh nghiệm tự vệ và dễ trở thành nạn nhân.
          ---
          Hay lên 3 ý tưởng cho truyện tranh ngắn (5-10 trang) về chủ đề trên.
          """
      }
  ]
)

print(response.choices[0].message.content)