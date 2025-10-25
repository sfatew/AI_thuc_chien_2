from openai import OpenAI
import base64

# --- Cấu hình ---
AI_API_BASE = "https://api.thucchien.ai/v1"
AI_API_KEY = "sk-lf5B4qMues54SaP4etI4KQ" # Thay bằng API key của bạn

# --- Khởi tạo client ---
client = OpenAI(
  api_key=AI_API_KEY,
  base_url=AI_API_BASE,
)

page_content = [
"Tạo ảnh màu và không hiện chữ làm trang bìa với hình ảnh các nhân vật",
"An mê game gacha. dùng toàn bộ tiền tiêu vặt để nạp, tham gia các sự kiện của game. Được bạn bè trên game mến mộ, tin tưởng.",
" An đang say sưa xem livestream của idol. Bỗng trên chat gắn link 'sự kiện đặc biệt' giả mạo trang của streamer, hứa hẹn tặng vật phẩm game độc quyền cho 100 người nhanh nhất click vào link và đăng nhập. An reo lên sung sướng.",
" Minh đi ngang qua, nhìn vào màn hình và cảnh báo: 'Coi chừng link lạ đó, An. Nhìn tên miền có vẻ không đúng lắm!'. An gạt đi: 'Ông thì biết gì! Cơ hội ngàn năm có một!'. An vội vàng click và điền thông tin tài khoản game của mình.",
" Màn hình tải một lúc rồi báo lỗi. An bực bội nghĩ mình đã chậm chân. Lát sau, cậu nhận được thông báo tài khoản game đã bị đăng nhập từ một nơi khác và mật khẩu đã bị đổi. An hoảng hốt.",
"Kẻ lừa đảo dùng tài khoản của An nhắn tin cho tất cả bạn trong game (trong đó có Minh), bịa chuyện An đang cần tiền gấp để mua thẻ game trả nợ và nhờ mọi người nạp thẻ cào gửi qua. Một vài người bạn đã tin và gửi mã thẻ.",
"Minh nhận được tin nhắn và ngay lập tức nhận ra điều bất thường. Cậu gọi điện trực tiếp cho An. An bật khóc kể lại sự việc. Minh hướng dẫn An cách báo cáo tài khoản bị hack, cảnh báo bạn bè và thay đổi mật khẩu của tất cả các tài khoản khác có liên quan.",
"An ngồi thẫn thờ, vừa mất tài khoản game tâm huyết, vừa làm liên lụy đến bạn bè. Minh an ủi An. Lời kết truyện hiện lên trên khung tranh: **'Một cú click vội vã, trả giá bằng niềm tin và công sức. Hãy luôn 'Kiểm tra kỹ - Suy nghĩ chậm' trước mọi đường link hấp dẫn.'** Kèm theo đó là hình ảnh minh họa cách nhận biết một đường link giả mạo.",
]

for i in range(len(page_content)):
    # --- Bước 1: Gọi API để tạo hình ảnh ---
    page = []
    environment = ""
    if i>=1:    environment = "Lớp học Việt Nam giờ nghỉ"
    color = "Black/White"
    if i==0:    color = "Color"
    try:    
        response = client.chat.completions.create(
            model="gemini-2.5-flash-image-preview",
            messages=[
                {
                    "role": "user",
                    "content": f"""
                        [Subject] 
                        **Page {i+1}**:
                        {page_content[i]}

                        [Setting]
                        *   **Thể loại:** Đời thường, Bài học cảnh tỉnh.
                        *   **Tóm tắt:** Câu chuyện theo chân An, một nam sinh lớp 10 mê game và thần tượng một streamer nổi tiếng. Vì một phút cả tin và ham muốn có được vật phẩm "hiếm", An đã sập bẫy của kẻ lừa đảo.
                        *   **Nhân vật:**
                            *   **An:** Nam sinh năng động, hơi bốc đồng, mê game. Tóc đen chỉ áo sơ mi quần dài
                            *   **Minh:** Bạn thân của An, cẩn thận và hiểu biết hơn về công nghệ. Tóc đen, đeo kính chỉ áo sơ mi quần dài

                        [Environment]
                        {environment}

                        [Style/Medium] 
                        Manga

                        [Color Palette] 
                        {color}

                        [Mood/Atmosphere] 

                        [Composition Details]
                        An sử dụng điện thoại

                        [Camera Position]
                        Thêm khung hiển thị màn hình điện thoại An ở góc phải

                        [Artist/Reference Style]
                        Studio Ghibli

                        [Requirement]
                        Blank conversation bubble

                        [Previous_pages]
                        {' '.join(page)}
                        """
                }
            ],
            modalities=["image"]  # Chỉ định trả về dữ liệu ảnh
        )

        # Trích xuất dữ liệu ảnh base64
        base64_string = response.choices[0].message.images[0].get('image_url').get("url")
        print("Image data received successfully.")
        page.append(base64_string)

        # --- Bước 2: Giải mã và lưu hình ảnh ---
        if ',' in base64_string:
            header, encoded = base64_string.split(',', 1)
        else:
            encoded = base64_string

        image_data = base64.b64decode(encoded)

        with open(f"generated_chat_image_{i}.png", 'wb') as f:
            f.write(image_data)
            
        print(f"Image saved to generated_chat_image_{i}.png")

    except Exception as e:
        print(f"An error occurred: {e}")
