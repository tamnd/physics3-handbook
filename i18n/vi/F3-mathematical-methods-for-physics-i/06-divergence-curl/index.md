---
title: Divergence và rôta
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/index.md
source_hash: "28b270ee"
translator: agent
reviewed_by: ""
---

Hãy mở vòi nước trên một bồn rửa đã rút nút, và quan sát mặt nước (@fig:dvc-opening). Ở chỗ tia nước rơi xuống, nước loang ra mọi phía. Gần lỗ thoát, nước vừa chảy vào vừa quay quanh lỗ. Rắc một nhúm tiêu lên mặt nước, bạn sẽ thấy cả hai chuyển động: các hạt tiêu trôi ra xa tia nước, rồi đi vòng quanh lỗ thoát trước khi rơi xuống.

::: figure fig:dvc-opening {fig=f3-06-opening width=1}
Dòng chảy trên mặt nước trong một bồn rửa, nhìn từ trên xuống. Tia nước từ vòi rơi xuống ở bên trái, và nước thoát qua lỗ ở bên phải. Các mũi tên chỉ dòng chảy, và một bánh xe cánh gạt nhỏ nổi trong mỗi vùng.
:::

Trên mặt nước này có hai chỗ đặc biệt. Ở tia nước, nước từ trên cao rơi xuống và loang ra, nên trên bản đồ của mặt nước, tia nước là một nguồn. Ở lỗ thoát, nước rời mặt nước đi xuống, nên lỗ thoát là một giếng, và gần đó nước còn quay nữa. Ở mọi chỗ khác, nước chảy dọc theo mặt, không thêm vào cũng không mất đi. Để tìm những chỗ như vậy trên bản đồ của một dòng chảy, bạn hỏi hai điều về mỗi điểm. Lượng nước chảy ra khỏi một vùng nhỏ quanh điểm đó có nhiều hơn lượng chảy vào không? Và nước ở đó có xoáy không, tức là có làm quay một bánh xe cánh gạt nhỏ không?

Chương này biến hai câu hỏi đó thành hai đạo hàm của một trường vectơ. Divergence, $\nabla \cdot \mathbf{v}$, là lượng chảy ra khỏi một hộp nhỏ, tính trên một đơn vị thể tích. Nó cho biết nguồn tại một điểm mạnh đến đâu. Rôta, $\nabla \times \mathbf{v}$, là lưu số quanh một vòng kín nhỏ, tính trên một đơn vị diện tích. Nó đo sự quay tại một điểm, và một bánh xe cánh gạt nhỏ quay với tốc độ góc bằng một nửa độ lớn của rôta. Bạn tính cả hai từ các đạo hàm riêng của các thành phần của trường, như đã tính gradient ở Chương 5.

Cũng hai đạo hàm đó cho biết một trường do đâu mà có. Trường hấp dẫn của một hành tinh chỉ có divergence ở nơi có khối lượng, và không có rôta. Từ trường của một dây dẫn chỉ có rôta bên trong dây, nơi dòng điện chạy. Từ trường của một nam châm không có divergence ở bất kì đâu: không có từ tích nào làm nguồn cho một đường sức. Chương 8 biến những phát biểu này thành các định luật của trường.

Ở đây bạn học cách tính hai đạo hàm, cách đọc chúng, và cách ước lượng chúng từ một lưới các giá trị đo. Lưới thứ nhất là một bản đồ các dòng hải lưu, trên đó các xoáy nước hiện ra qua rôta. Lưới thứ hai là một bản đồ từ trường của một nam châm, do chính bạn đo bằng điện thoại.

Các chứng minh có trong Math 3.0, tập math3:N2. Chương 15 của tập đó nói về divergence và rôta, còn Chương 13 nói về rôta vô hướng trong mặt phẳng cùng định lí Green. Hai đồng nhất thức của @sec:dvc-identities dựa trên tính đối xứng của các đạo hàm cấp hai, có trong Chương 6. Ở đây mỗi đạo hàm bắt đầu từ một dòng chảy mà bạn hình dung được và kết thúc bằng một con số mà bạn kiểm tra được.

## Mục tiêu

Sau chương này bạn có thể:

- tính divergence của một trường và hiểu nó là cường độ nguồn trên một đơn vị thể tích;
- tính rôta của một trường và hiểu nó là sự quay trên một đơn vị diện tích, với phép thử là một bánh xe cánh gạt;
- dùng divergence và rôta của các trường trong chất lưu, của trường hấp dẫn và của nam châm, và nói đại lượng nào bằng không, vì sao;
- dùng hai đồng nhất thức, rot grad $= 0$ và div rot $= 0$, để kiểm tra xem một lực có thể có thế năng hay không;
- ước lượng divergence và rôta của một trường đo được từ một lưới giá trị bằng sai phân hữu hạn, và nói bước lưới ảnh hưởng đến giá trị ước lượng thế nào;
- lập bản đồ từ trường của một nam châm bằng điện thoại, và chứng tỏ rằng ở ngoài nam châm, divergence và rôta của từ trường gần bằng không.

## Bạn đã sẵn sàng chưa?

Bạn cần các đạo hàm riêng và các trường vectơ của Chương 5, tích có hướng của Chương 1, và vận tốc góc của một vật quay trong vật lí phổ thông (S15). Hãy thử các câu hỏi sau. Nếu trả lời sai câu nào, hãy đọc lại phần ghi ở cuối câu đó.

::: check chk:dvc-ready
1. Tìm $\partial f/\partial x$ và $\partial f/\partial y$ với $f = x^2 y + 3y$. (@sec:grd-scalar-fields)
2. Vẽ các mũi tên của trường $\mathbf{v} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ tại bốn điểm $(1, 0)$, $(0, 1)$, $(-1, 0)$ và $(0, -1)$. Dòng chảy đi quanh gốc tọa độ theo chiều nào? (@sec:grd-vector-fields)
3. Tìm $\hat{\mathbf{x}} \times \hat{\mathbf{y}}$ và $\hat{\mathbf{z}} \times \hat{\mathbf{x}}$. (@sec:vec-cross-product)
4. Một bàn xoay quay với tốc độ góc \qty{3.5}{rad/s}. Tìm tốc độ của một điểm cách trục quay \qty{0.10}{m}. (S15, chuyển động quay)
5. Nước chảy qua một ống với lưu lượng \qty{0.20}{L/s}. Trong một phút có bao nhiêu nước chảy qua? Nếu ống có tiết diện \qty{2.0}{cm^2}, tốc độ trung bình của nước là bao nhiêu? (vật lí phổ thông)
:::

## Dự đoán

::: figure fig:dvc-predict {fig=f3-06-predict width=1}
Ba dòng chảy trong một mặt phẳng, vẽ bằng các mũi tên. (a) Dòng chảy đi lên ở mọi nơi, nhanh hơn về bên phải. (b) Dòng chảy đi quanh tâm, càng xa càng chậm. (c) Dòng chảy đi quanh tâm, càng xa càng nhanh. Một bánh xe cánh gạt nhỏ đặt tại điểm P trong mỗi dòng.
:::

Trước khi đọc tiếp, hãy nhìn @fig:dvc-predict và viết ra câu trả lời của bạn. Trong ba dòng chảy, dòng nào làm bánh xe cánh gạt tại P quay, và quay theo chiều nào? Ở (a) mọi đường dòng đều thẳng, còn ở (b) mọi đường dòng đều là đường tròn. Có phải dòng chảy cong luôn làm quay bánh xe, còn dòng chảy thẳng thì không bao giờ? @sec:dvc-examples cho câu trả lời, và @exr:dvc-predict-check yêu cầu bạn tính.
