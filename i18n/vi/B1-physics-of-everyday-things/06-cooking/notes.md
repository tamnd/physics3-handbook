---
title: Ghi chú
source: content/B1-physics-of-everyday-things/06-cooking/notes.md
source_hash: "1826c6bd"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Fourier và dòng nhiệt.** Nhiệt truyền qua một vật rắn như thế nào? Năm 1822, Fourier trả lời câu hỏi này bằng hai định luật. Mật độ dòng nhiệt tỉ lệ với gradien nhiệt độ. Một phần nhỏ của vật nóng lên đúng bằng lượng nhiệt đi vào trừ lượng nhiệt đi ra. Gộp lại, hai định luật cho phương trình truyền nhiệt của @sec:cok-diffusion. Để giải phương trình trong một tấm, Fourier viết trạng thái ban đầu thành tổng của các hàm sin và cosin, tức chuỗi của @eq:cok-slab-series [@fourier1822].

**Vật lí của quả trứng.** Quả trứng luộc từ lâu đã là phép thử cho vật lí của việc nấu ăn. Vega và Mercadé-Prieto ngâm trứng trong các nồi nước từ $\qty{60}{°C}$ tới $\qty{70}{°C}$ trong thời gian dài và đo xem lòng trắng và lòng đỏ đông lại ra sao. Họ so sánh các thời gian ấy với một mô hình dẫn nhiệt và thấy lòng đỏ đông lại trong một khoảng nhiệt độ hẹp [@vega2011].
:::

## Nguồn và tài liệu đọc thêm

- **Truyền nhiệt.** Bergman và các đồng nghiệp trình bày sự dẫn nhiệt trong thành, tấm và hình cầu, kèm bảng nghiệm dạng chuỗi và tính chất của các vật liệu [@bergman2011]. Sách viết cho các khoá học kĩ thuật và dùng giải tích của chương này.
- **Tính chất của nước.** NIST WebBook cho khối lượng riêng, nhiệt dung, độ dẫn nhiệt và nhiệt độ sôi của nước ở mọi nhiệt độ và áp suất. Các giá trị của nó lấy từ hệ công thức của Wagner và Pruss [@lemmon2026; @wagner2002].
- **Trứng.** Vega và Mercadé-Prieto mô tả các quả trứng trong nồi nước và sự đông lại của lòng đỏ [@vega2011]. Bài báo chỉ cần phương trình truyền nhiệt của chương này.
- **Thành phần thực phẩm.** Các bảng của USDA cho lượng nước trong mỗi loại thực phẩm và khối lượng của các khẩu phần thường gặp [@usda2019sr].

## Giới hạn của mô hình

- **Tính chất không đổi.** Phương trình truyền nhiệt của @sec:cok-diffusion coi $k$, $\rho$ và $c_p$ là hằng số. Trong thức ăn thật, chúng thay đổi khi thức ăn chín. Thịt mất nước và co lại, còn protein của trứng thu một ít nhiệt khi đông lại.
- **Nhiệt độ bề mặt.** Các mô hình giữ bề mặt ở nhiệt độ của nước. Quả trứng lạnh trước hết làm nguội nước quanh nó, và nồi quá nhỏ có thể ngừng sôi một lúc.
- **Một chất duy nhất.** Quả trứng mô hình có một giá trị $D$ và không có vỏ. Lòng đỏ có $D$ nhỏ hơn lòng trắng, còn vỏ và túi khí làm nhiệt đi chậm hơn một chút. Vega và Mercadé-Prieto thấy quả trứng trong nồi nước gần $\qty{65}{°C}$ nóng lên nhanh hơn dự đoán của một mô hình như vậy [@vega2011].
- **Hình dạng.** Quả trứng không phải hình cầu, và miếng bít tết không phải tấm rộng vô hạn. Miếng bít tết cũng mất nhiệt qua các mép, còn quả trứng dài hơn rộng. Định luật bình phương vẫn đúng với các vật cùng hình dạng.

## Ứng dụng ngày nay

- **Nấu trong nồi nước.** Nồi nước được giữ ở nhiệt độ cuối cùng của thức ăn cho phép tâm đạt nhiệt độ đó mà phía ngoài không bị chín quá. Thời gian của @eq:cok-slab-time cho biết thức ăn phải ở trong nồi ít nhất bao lâu.
- **An toàn thực phẩm.** Các bảng thời gian nấu và làm nguội, như bảng cho gà tây trong @sec:cok-diffusion, tuân theo định luật bình phương. Chúng được kiểm tra bằng nhiệt kế đặt ở tâm.
- **Chảo.** Nhà sản xuất đặt một lớp nhôm hoặc đồng vào đáy chảo thép. Trong lớp này nhiệt lan sang ngang trước khi tới thức ăn.

## Thảo luận

- Công thức nấu ăn ghi một thời gian luộc trứng. Nó còn phải nói thêm điều gì để thời gian ấy đúng trong căn bếp của bạn?
- Quay một tảng thịt lớn ở nhiệt độ lò thấp hơn trong thời gian dài hơn có tốt hơn không? Hãy dùng phân bố erf của @sec:cok-diffusion để lập luận.
- Vì sao người nấu ăn trên núi cao có thể dùng nồi áp suất?

## Đi tiếp đến đâu

Thức ăn phần lớn là nước, nên thời gian nấu do tốc độ khuếch tán của nhiệt quyết định. Thời gian tăng theo bình phương của kích thước, chia cho hệ số khuếch tán $D$. Cùng phương trình truyền nhiệt ấy mô tả sự nguội đi của một hành tinh và sự lan của thuốc nhuộm trong nước, với những giá trị $D$ khác. Trong A1, ánh sáng của Mặt Trời rời lõi theo một bước đi ngẫu nhiên. Khoảng cách nó đi được tăng theo căn bậc hai của số bước, cũng là định luật bình phương ấy. Trong phần thứ hai của chương này, nhiệt tới thức ăn từ không khí trong lò nướng và từ vi sóng.
