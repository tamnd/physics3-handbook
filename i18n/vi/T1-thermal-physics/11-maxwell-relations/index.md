---
title: Các hệ thức Maxwell
source: content/T1-thermal-physics/11-maxwell-relations/index.md
source_hash: "0d28dd15"
translator: agent
reviewed_by: ""
---

::: figure fig:mxr-opening {fig=t1-11-opening width=1}
Hình vẽ một dây cao su bản rộng. (a) Lúc nghỉ, ở nhiệt độ phòng. (b) Bị kéo nhanh tới bốn lần chiều dài, tô theo màu của camera nhiệt. Mô hình của @sec:mxr-rubber cho thấy dây ấm hơn phòng khoảng \qty{1.6}{K}.
:::

Lấy một dây cao su bản rộng, kéo nhanh rồi chạm nó lên môi. Dây ấm. Giữ dây căng nửa phút, thả nhanh cho nó co về rồi chạm lại lần nữa. Giờ dây mát (@fig:mxr-opening). Chẳng có gì cọ xát dây, nên ma sát không làm nó ấm. Hơi ấm ấy từ đâu đến, và nó đi đâu?

Lời đáp đến từ một chỗ bất ngờ: các quy tắc của đạo hàm riêng. Một hàm hai biến có hai độ dốc, và độ dốc của độ dốc này theo biến kia bằng độ dốc của độ dốc kia theo biến này. Áp dụng cho các năng lượng của Chương 10, điều đơn giản ấy cho bốn phương trình, gọi là các hệ thức Maxwell. Mỗi hệ thức gắn một thay đổi của entropy với một thay đổi của áp suất, thể tích hoặc nhiệt độ. Không dụng cụ nào đọc được entropy, còn các đại lượng kia thì đọc được. Nhờ thế, các hệ thức tìm ra entropy từ những phép đo trên bàn thí nghiệm.

Chương bắt đầu với chính các đạo hàm riêng, và với câu hỏi đại lượng nào được giữ cố định. Sau đó chương suy ra bốn hệ thức và đem chúng áp dụng cho nước và đồng. Cuối cùng là dây cao su, với lực căng chủ yếu đến từ entropy, cùng một bài thực hành để bạn cảm nhận và đo được điều đó.

Chương dùng phương trình cơ bản @eq:ent-fundamental, entropy của khí lí tưởng trong @sec:ent-changes và hai nhiệt dung của @sec:cal-cp-cv. Chương còn dùng năng lượng Helmholtz và năng lượng Gibbs của @sec:fre-helmholtz và @sec:fre-gibbs, cùng các vi phân và hình vuông của chúng.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một đạo hàm riêng của nhiệt động lực học cùng biến mà nó giữ cố định, và dùng quy tắc nghịch đảo và quy tắc vòng;
- suy ra bốn hệ thức Maxwell từ đẳng thức của các đạo hàm hỗn hợp cấp hai, và nhớ chúng nhờ hình vuông;
- tìm độ biến thiên của entropy theo áp suất từ sự nở của một vật, và $C_p - C_V$ từ hệ số nở và hệ số nén của nó;
- giải thích vì sao dây cao su ấm lên khi bị kéo và kéo mạnh hơn khi ấm;
- đo độ ấm lên của dây cao su và độ co ngắn của nó khi bị nung nóng.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Câu nào sai thì đọc lại @sec:ent-changes, @sec:cal-cp-cv, @sec:fre-helmholtz hoặc @sec:fre-gibbs.

::: check chk:mxr-ready
1. Với $z = x^2y^3$, tìm độ dốc của $z$ theo $x$ ở $y$ không đổi, và theo $y$ ở $x$ không đổi.
2. Viết vi phân $\mathrm{d}U$ của chất khí theo $\mathrm{d}S$ và $\mathrm{d}V$.
3. Một mol khí lí tưởng tăng gấp đôi thể tích ở nhiệt độ không đổi. Tìm độ biến thiên entropy của nó.
4. Tìm $C_p - C_V$ cho hai mol khí lí tưởng.
5. Viết các vi phân $\mathrm{d}F$ và $\mathrm{d}G$, và cho biết mỗi vi phân ứng với hai biến nào.
:::

## Dự đoán

Trước khi đọc tiếp, hãy nhìn @fig:mxr-predict. Một dây cao su bản rộng treo vào móc và giữ một chai nước \qty{1}{kg}. Bạn dùng máy sấy tóc thổi khí nóng vào dây. Chai sẽ hạ xuống, đứng yên hay được nâng lên? Hãy ghi lại dự đoán cùng lí do. @sec:mxr-rubber sẽ cho lời đáp.

::: figure fig:mxr-predict {fig=t1-11-predict width=0.7}
Một dây cao su treo vào móc và giữ một chai nước \qty{1}{kg}. Máy sấy tóc thổi khí ấm vào dây. Một cây thước dựng cạnh chai.
:::
