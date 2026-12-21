---
title: Divergence và rôta
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/index.md
source_hash: "24be2e7c"
translator: agent
reviewed_by: ""
---

Hãy mở vòi nước trên một bồn rửa đã rút nút, và quan sát mặt nước (@fig:dvc-opening). Ở chỗ tia nước rơi xuống, nước loang ra mọi phía. Gần lỗ thoát, nước quay quanh lỗ khi chảy vào. Rắc một nhúm tiêu lên mặt nước, và các hạt tiêu cho thấy cả hai chuyển động: chúng đi ra xa tia nước, và chúng đi vòng quanh lỗ thoát khi rơi vào.

::: figure fig:dvc-opening {fig=f3-06-opening width=1}
Dòng chảy trên mặt nước trong một bồn rửa, nhìn từ trên xuống. Tia nước từ vòi rơi xuống ở bên trái, và nước thoát qua lỗ ở bên phải. Các mũi tên chỉ dòng chảy, và một bánh xe cánh gạt nhỏ nổi trong mỗi vùng.
:::

Dòng chảy trên mặt nước có hai chỗ đặc biệt. Ở tia nước, nước đến từ trên cao và loang ra trên mặt: với một bản đồ của mặt nước, tia nước là một nguồn. Ở lỗ thoát, nước rời mặt nước đi xuống: lỗ thoát là một giếng. Và gần lỗ thoát nước quay. Xa những chỗ này, nước chảy dọc theo mặt, và không có nước nào được tạo ra hay mất đi. Hai câu hỏi về bản đồ dòng chảy chỉ ra những chỗ này. Tại một điểm, có nhiều nước chảy ra khỏi một vùng nhỏ quanh điểm đó hơn lượng chảy vào không? Và nước tại điểm đó có quay không, để một bánh xe cánh gạt nhỏ sẽ quay ở đó?

Chương này biến hai câu hỏi thành hai đạo hàm của một trường vectơ. Divergence, $\nabla \cdot \mathbf{v}$, là lượng chảy ra khỏi một hộp nhỏ trên một đơn vị thể tích: nó là cường độ của các nguồn tại một điểm. Rôta, $\nabla \times \mathbf{v}$, là lưu số quanh một vòng kín nhỏ trên một đơn vị diện tích: nó đo sự quay tại một điểm, và một bánh xe cánh gạt nhỏ quay với tốc độ góc bằng một nửa độ lớn của nó. Cả hai đều đến từ các đạo hàm riêng của các thành phần của trường, như gradient của Chương 5.

Cũng hai đạo hàm đó mô tả các trường của vật lí. Trường hấp dẫn của một hành tinh có divergence ở nơi có khối lượng và không ở đâu khác, và nó không có rôta. Từ trường của một dây dẫn chỉ có rôta bên trong dây, nơi dòng điện chạy. Từ trường của một nam châm không có divergence ở bất kì đâu: không có điện tích từ nào là nguồn của một đường sức. Chương 8 biến những phát biểu này thành các định luật của trường. Ở đây bạn học cách tính hai đạo hàm, cách đọc chúng, và cách ước lượng chúng từ một lưới các giá trị đo: một bản đồ các dòng hải lưu, nơi các xoáy hiện ra dưới dạng rôta, và một bản đồ từ trường của một nam châm, mà bạn đo bằng một chiếc điện thoại.

Math 3.0 cho các chứng minh. Divergence và rôta có trong math3:N2, Chương 15, rôta vô hướng trong mặt phẳng cùng định lí Green trong Chương 13, và tính đối xứng của các đạo hàm cấp hai, nền tảng của hai đồng nhất thức của @sec:dvc-identities, trong Chương 6. Ở đây mỗi đạo hàm bắt đầu từ một dòng chảy mà bạn có thể hình dung và kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- tính divergence của một trường và đọc nó như cường độ của một nguồn trên một đơn vị thể tích;
- tính rôta của một trường và đọc nó như sự quay trên một đơn vị diện tích, với một bánh xe cánh gạt làm phép thử;
- dùng divergence và rôta của các trường trong chất lưu, của trường hấp dẫn và của nam châm, và nói cái nào bằng không và vì sao;
- dùng hai đồng nhất thức, rot grad $= 0$ và div rot $= 0$, để kiểm tra xem một lực có thể đến từ một thế năng hay không;
- ước lượng divergence và rôta của một trường đo được từ một lưới giá trị bằng sai phân hữu hạn, và nói bước lưới thay đổi giá trị ước lượng thế nào;
- lập bản đồ từ trường của một nam châm bằng một chiếc điện thoại, và chứng tỏ rằng divergence và rôta của nó gần bằng không ở xa nam châm.

## Bạn đã sẵn sàng chưa?

Chương này dùng các đạo hàm riêng và các trường vectơ của Chương 5, tích có hướng của Chương 1, và vận tốc góc của một vật quay từ vật lí phổ thông (S15). Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:dvc-ready
1. Tìm $\partial f/\partial x$ và $\partial f/\partial y$ với $f = x^2 y + 3y$. (@sec:grd-scalar-fields)
2. Vẽ các mũi tên của trường $\mathbf{v} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ tại bốn điểm $(1, 0)$, $(0, 1)$, $(-1, 0)$ và $(0, -1)$. Dòng chảy đi quanh gốc tọa độ theo chiều nào? (@sec:grd-vector-fields)
3. Tìm $\hat{\mathbf{x}} \times \hat{\mathbf{y}}$ và $\hat{\mathbf{z}} \times \hat{\mathbf{x}}$. (@sec:vec-cross-product)
4. Một bàn xoay quay với \qty{3.5}{rad/s}. Tìm tốc độ của một điểm cách trục của nó \qty{0.10}{m}. (S15, chuyển động quay)
5. Nước chảy qua một ống với \qty{0.20}{L/s}. Bao nhiêu nước chảy qua trong một phút? Nếu ống có tiết diện \qty{2.0}{cm^2}, tốc độ trung bình của nước là bao nhiêu? (vật lí phổ thông)
:::

## Dự đoán

::: figure fig:dvc-predict {fig=f3-06-predict width=1}
Ba dòng chảy trong một mặt phẳng, mỗi dòng được vẽ bằng các mũi tên của nó. (a) Dòng chảy đi lên ở mọi nơi, nhanh hơn về bên phải. (b) Dòng chảy đi quanh tâm, càng xa càng chậm. (c) Dòng chảy đi quanh tâm, càng xa càng nhanh. Một bánh xe cánh gạt nhỏ đặt tại điểm P trong mỗi dòng.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi sau về @fig:dvc-predict. Trong dòng chảy nào trong ba dòng thì bánh xe cánh gạt tại P quay, và quay theo chiều nào? Trong (a) mọi đường dòng đều thẳng. Trong (b) mọi đường dòng là một đường tròn. Một dòng chảy cong có luôn làm quay bánh xe không, và một dòng chảy thẳng có bao giờ làm quay bánh xe không? @sec:dvc-examples đưa ra câu trả lời, và @exr:dvc-predict-check yêu cầu bạn tính chúng.
