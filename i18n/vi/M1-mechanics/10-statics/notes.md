---
title: Ghi chú
source: content/M1-mechanics/10-statics/notes.md
source_hash: "3223434b"
translator: agent:m1ch10
reviewed_by: ""
---

## Lịch sử

Tĩnh học là phần lâu đời nhất của cơ học mà ngày nay đọc vẫn thấy là vật lí. Vào thế kỉ thứ ba trước Công nguyên, Archimedes ở Syracuse viết *On the Equilibrium of Planes*. Ông lấy làm tiên đề rằng các trọng lượng bằng nhau ở các khoảng cách bằng nhau thì cân bằng, còn các trọng lượng không bằng nhau ở các khoảng cách bằng nhau thì không, và từ đó ông chứng minh định luật đòn bẩy, @eq:lever-law. Trong cùng tác phẩm đó, ông tìm được trọng tâm của một tam giác và của một hình bình hành. Một tác giả đời sau, Pappus ở Alexandria, gán cho ông câu nói nổi tiếng “hãy cho tôi một chỗ đứng, tôi sẽ nâng cả Trái Đất”.

Gần hai nghìn năm sau, năm 1586, kĩ sư người Flanders Simon Stevin xuất bản *De Beghinselen der Weeghconst*, tức những nguyên lí của nghệ thuật cân. Ông tìm lực giữ một vật trên một mặt dốc nhẵn bằng một thí nghiệm tưởng tượng. Một chuỗi hạt khép kín vắt qua một hình tam giác không tự quay, vì nếu nó quay thì nó sẽ quay mãi mãi. Từ đó ông rút ra định luật mặt phẳng nghiêng và một dạng ban đầu của quy tắc cộng lực như cộng vectơ. Ông thích lập luận này đến mức đặt hình vẽ chuỗi hạt lên trang bìa cuốn sách của mình. Bộ bài giảng Feynman kể lại câu chuyện và dùng lập luận này [@feynman1963, Chương 4]. Năm 1687, Pierre Varignon chứng minh rằng mômen của tổng các lực đặt tại một điểm bằng tổng các mômen của chúng, quy tắc nằm sau mỗi phương trình mômen lực của chương này.

## Ứng dụng ngày nay

Mỗi tòa nhà, cây cầu và cần trục đều bắt đầu như một bài toán tĩnh học: các tải trọng, các lực đỡ và lực trong mỗi thanh, như trong @ex:beam-two-loads và @ex:roof-truss. Các kĩ sư thêm một hệ số an toàn rồi kiểm tra ứng suất trong mỗi thanh so với độ bền của vật liệu, như trên @fig:stress-strain. Bảng tải trọng trong cabin của mỗi cần trục được lập từ phương trình mômen lực của @exr:tower-crane. Trong y học và thể thao, các lực tác dụng lên khớp và cơ, như trong @ex:biceps và @exr:knee-squat, giải thích vì sao nâng vật khi lưng cong gây đau và cách thiết kế dụng cụ và ghế ngồi để giảm tải. Các robot đi bộ giữ điểm nằm dưới trọng tâm của chúng ở bên trong diện tích của bàn chân, điều mà phần còn lại của chương này xem xét.

## Các sách khác

Morin dành cho tĩnh học một chương riêng, với nhiều bài toán khó về cân bằng lực và mômen lực, kèm lời giải đầy đủ [@morin2008, Chương 2]. Kleppner và Kolenkow coi cân bằng của vật rắn là một trường hợp riêng của chuyển động quay quanh một trục cố định, với cách xử lí vectơ cẩn thận [@kleppner2014]. French giải các trường hợp thực tế với các lực được vẽ theo tỉ lệ [@french1971]. Bộ bài giảng Feynman rút ra định luật đòn bẩy từ định luật bảo toàn năng lượng, tức nguyên lí công khả dĩ, một con đường thứ hai dẫn đến mọi kết quả của chương này [@feynman1963, Chương 4].

## Thảo luận

- Một người bạn nói rằng một cuốn sách nằm yên trên bàn không chịu lực nào. Bạn thuyết phục người bạn đó thế nào rằng có hai lực, và chúng triệt tiêu nhau?
- Một cái cờ lê cán dài nới được một con ốc chặt mà cờ lê cán ngắn không nới được. Cờ lê dài có cho bạn nhiều năng lượng hơn không? Lợi thế đến từ đâu?
- Một số cây cầu được xây sao cho lực trong mọi thanh đều suy ra được chỉ từ tĩnh học, còn một số khác được cố ý làm siêu tĩnh. Kĩ sư được gì và mất gì với mỗi lựa chọn?

## Đi tiếp đến đâu

Phần còn lại của chương này áp dụng phương pháp cho một cái thang, nơi lực ma sát có mặt trong các phương trình, và hỏi một vị trí cân bằng có còn giữ được sau một cú đẩy nhẹ hay không. Chương 11 quay lại với một trường hấp dẫn thay đổi từ điểm này sang điểm khác, nguyên nhân của độ dời nhỏ trên @fig:cg-tall-building và của thủy triều. Tập M2, Dao động và Sóng, bắt đầu từ một vật bị đẩy lệch một chút khỏi vị trí cân bằng bền và dao động quanh vị trí đó. Tập M3, Cơ học giải tích, biến định luật đòn bẩy thành nguyên lí công khả dĩ, nguyên lí cho các điều kiện cân bằng của một hệ bất kì từ năng lượng của nó. Tập M7, Cơ học môi trường liên tục và Lí thuyết đàn hồi, thêm vào những thay đổi hình dạng mà mô hình vật rắn bỏ qua: ứng suất và biến dạng trong một cái dầm, lực trong các kết cấu siêu tĩnh, và hiện tượng mất ổn định của một thanh chống.
