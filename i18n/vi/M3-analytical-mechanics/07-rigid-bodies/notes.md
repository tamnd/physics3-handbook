---
title: Ghi chú
source: content/M3-analytical-mechanics/07-rigid-bodies/notes.md
source_hash: "66e77668"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Euler xây dựng cơ học vật rắn trong cuốn *Theoria motus corporum solidorum seu rigidorum* [@euler1765]. Ông đặt tên cho mômen quán tính, tổng của mỗi khối lượng nhân với bình phương khoảng cách từ nó đến một trục. Ông chứng tỏ rằng mọi vật đều có ba trục vuông góc với nhau qua khối tâm, quanh đó nó có thể quay tự do. Ông gọi chúng là các trục chính. Cuốn sách cũng viết các phương trình chuyển động của @sec:rgd-euler-equations trong các trục này. Bảng chín số của @sec:rgd-inertia-tensor ra đời muộn hơn.
:::

::: note {for=history}
Chasles phát biểu định lí của @sec:rgd-angular-velocity trong một ghi chú ngắn năm 1830 [@chasles1830]. Nhan đề dài của nó nói về "sự dời chỗ hữu hạn hay vô cùng nhỏ của một vật rắn tự do". Ông viết rằng mọi sự dời chỗ của vật rắn đều là một phép quay quanh một đường thẳng cùng với một phép trượt dọc đường thẳng ấy. Dạng cho vận tốc, với một trục vít tại mỗi thời điểm, là trường hợp vô cùng nhỏ. Định lí của ông mở đầu lí thuyết vít, mà các kĩ sư vẫn dùng cho khớp của rô-bốt.
:::

::: note {for=history}
Poinsot đọc công trình *Théorie nouvelle de la rotation des corps* trước Viện Hàn lâm Khoa học Paris ngày 19 tháng 5 năm 1834 [@poinsot1834]. Ông muốn một bức tranh, không phải một công thức. Ông tìm các trục quay tự do của vật bằng hình học. Ông cũng chứng tỏ rằng vật tự do chuyển động như thể elipxoit quán tính của nó lăn trên một mặt phẳng cố định. Đó là bức tranh ở cuối @sec:rgd-kinetic-energy. Mặt phẳng tiếp xúc của ông, luôn là cùng một mặt phẳng trong không gian, là mặt phẳng vuông góc với mômen động lượng không đổi.
:::

::: note {for=history}
Chandler xem lại các ghi chép cũ về vĩ độ, và ông không giả định trước một chu kì nào. Năm 1891, ông công bố một dao động lắc của cực với chu kì khoảng 427 ngày [@chandler1891]. Các nhà thiên văn đã tìm mười tháng của Euler từ lâu mà không thấy gì, nên kết quả làm họ ngạc nhiên. Một năm sau, Newcomb chỉ ra rằng Trái Đất hơi biến dạng theo chính sự quay của nó, và điều đó làm chu kì dài ra [@newcomb1892].
:::

::: note {for=history}
Sự lật quanh trục giữa có hai tên gọi phổ biến, định lí vợt tennis và hiệu ứng Dzhanibekov, theo tên nhà du hành vũ trụ ở @sec:rgd-intermediate-axis. Phần toán học của nó có từ thời Euler và Poinsot. Một cây vợt bị tung còn cho thấy một hiệu ứng thứ hai, một nửa vòng quay gần đúng quanh cán sau mỗi lần lật. Năm 2020, Mardešić và các cộng sự giải thích nửa vòng quay ấy bằng hình học của các đường đi trên @fig:rgd-ellipsoid [@mardesic2020].
:::

## Đi tiếp về đâu

Chương này mô tả sự quay của vật rắn bằng một vectơ, vận tốc góc, và bằng trục vít của Chasles. Nó rút ra tenxơ quán tính từ động năng và tìm các trục chính. Sau đó các phương trình Euler cho thấy vì sao sự quay quanh trục giữa không thể kéo dài, và một lần lật mất bao lâu. Con quay đối xứng tự do cho dao động lắc của Trái Đất, và bài thực hành ghi lại các lần lật của một chiếc điện thoại. Chương 8 mô tả sự quay bằng ba góc Euler và đặt con quay trong trọng trường. Trong Q3, cùng tenxơ này cho các mức năng lượng của một phân tử quay, với năng lượng $L^2/2I$ cho mỗi trục.

## Các sách khác

Goldstein, Poole và Safko [@goldstein2002classical] trình bày ma trận quay, vận tốc góc và định lí Chasles, rồi tenxơ quán tính, các trục chính và bức tranh của Poinsot. Landau và Lifshitz [@landau1976] đưa ra vận tốc góc, tenxơ quán tính và mômen động lượng của vật rắn trong vài trang. Sau đó họ giải chính xác vật tự do có ba mômen khác nhau, bằng các hàm elliptic. Taylor [@taylor2005] giải chi tiết tenxơ quán tính, các trục chính và các phương trình Euler với nhiều ví dụ ở trình độ của chương này. Ông cũng xét tính bền của ba trục. Curtis [@curtis2020] dùng cùng các công cụ cho tàu vũ trụ, và chỉ ra vì sao một con tàu mất năng lượng cuối cùng sẽ quay quanh trục có mômen lớn nhất.
