---
title: Ghi chú
source: content/A1-astronomy/06-distances-to-the-stars/notes.md
source_hash: "4e5d7ac0"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

Các nhà trắc địa đã tìm khoảng cách bằng tam giác từ rất lâu trước các nhà thiên văn. Họ đo một đường đáy và các góc từ hai đầu của nó đến một điểm ở xa, và điểm càng xa thì đường đáy cần càng dài [@fraknoi2022, Section 19.2]. Thí nghiệm làm đúng như vậy với một máy ảnh, và đọc góc từ các điểm ảnh.

## Ứng dụng ngày nay

Hai camera đặt cách nhau một đường đáy đã biết tìm độ sâu theo cùng cách đó. Độ dịch của một điểm giữa hai ảnh cho khoảng cách của nó, bằng đường đáy nhân tiêu cự tính bằng điểm ảnh rồi chia cho độ dịch [@szeliski2022]. Ngày nay việc hiệu chuẩn một camera theo cách của Zhang: các ảnh chụp một mẫu phẳng đã biết kích thước từ vài hướng cho tiêu cự tính bằng điểm ảnh và độ méo của ống kính [@zhang2000]. Vật đã biết kích thước của thí nghiệm là trường hợp đơn giản nhất của cách này.

## Sách khác

- Sách mở của OpenStax trình bày phép đo tam giác và thị sai của các ngôi sao cùng nhau, ở mức của chương này [@fraknoi2022, Section 19.2].
- Taylor chỉ ra cách hai đại lượng có chung một sai số kết hợp với nhau, với hiệp phương sai mà thang góc của thí nghiệm mang vào [@taylor1997, Chapter 9].
- GUM cho quy tắc với các đại lượng đầu vào có tương quan, như thang góc và đường đáy của một chiếc điện thoại đối với mọi cặp ảnh của nó [@jcgm2008gum, Section 5.2].

## Thảo luận

- Thang góc của điện thoại đi vào mọi số đọc, nên một thang góc sai làm mọi khoảng cách sai cùng một hệ số. Những câu hỏi nào bạn vẫn trả lời được với một chiếc điện thoại chưa bao giờ được hiệu chuẩn?
- Kết quả của bạn và bản đồ khác nhau 5 phần trăm, nhiều hơn cả hai độ bất định. Bạn tin bên nào, và bạn sẽ tìm ra bằng cách nào?
- Đường đáy dài hơn cho độ dịch lớn hơn. Điều gì ngăn bạn dùng một đường đáy $\qty{100}{m}$ cho một tòa tháp cách $\qty{500}{m}$?
- Một nhà trắc địa, một nhà thiên văn và một chiếc ô tô có hai camera đều đo khoảng cách bằng tam giác. Điều gì đặt ra đường đáy dài nhất cho mỗi bên?

## Đi tiếp đến đâu

Với quỹ đạo của Trái Đất làm đường đáy, cùng tam giác đó cho thị sai của các ngôi sao, @sec:dst-parallax, và danh mục của Gaia, @sec:dst-gaia. Chương 8 làm việc với số liệu của Gaia và lọc theo sai số của thị sai. Chương 11 bắt đầu bậc thang khoảng cách từ các thị sai, vốn cố định điểm không của các sao Cepheid.
