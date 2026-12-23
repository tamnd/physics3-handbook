---
title: Vectơ
source: content/S14-motion-and-newtons-laws/05-two-dimensions/01-tdm-vectors.md
source_hash: "6cfcb46b"
translator: agent
reviewed_by: ""
---

Một số đại lượng chỉ cần một con số và một đơn vị, nhưng những đại lượng khác cần thêm một hướng. Làm sao cộng hai đại lượng như thế khi chúng chỉ theo những hướng khác nhau? Mục này vẽ chúng thành các mũi tên, rồi cộng và trừ chúng.

## Đại lượng vô hướng và vectơ

Một **đại lượng vô hướng** là một đại lượng chỉ có độ lớn: một khối lượng \qty{2}{kg}, một thời gian \qty{5}{s}, một quãng đường \qty{700}{m}. Một **vectơ** là một đại lượng có độ lớn và hướng: một độ dịch chuyển \qty{500}{m} về phía bắc, một vận tốc \qty{10}{m/s} về phía đông. Trong sách in, vectơ được viết bằng chữ in đậm, đứng, như $\mathbf{v}$. Độ lớn của nó được viết bằng cùng chữ đó in nghiêng, $v$, và độ lớn không bao giờ âm. Trên một đường thẳng, ở Chương 2, một dấu cho biết chiều, nhưng một mặt phẳng có nhiều hơn hai hướng, nên ta vẽ một mũi tên. Chiều dài của mũi tên chỉ độ lớn theo một tỉ lệ, và mũi tên chỉ theo hướng đó.

@fig:tdm-map-walk cho thấy vì sao sự khác nhau này quan trọng. Một người đi bộ đi \qty{200}{m} về phía đông, \qty{300}{m} về phía bắc và \qty{200}{m} về phía đông dọc theo các con phố (số liệu giả định). Quãng đường đã đi là một đại lượng vô hướng, $200 + 300 + 200 = \qty{700}{m}$, còn độ dịch chuyển là một vectơ, tức mũi tên từ điểm xuất phát tới điểm kết thúc. Trên bản đồ, với các ô vuông \qty{100}{m}, nó là 4 ô về phía đông và 3 ô về phía bắc, và một cây thước cho 5 ô, tức là \qty{500}{m}. Quãng đường phụ thuộc vào đường đi, nhưng độ dịch chuyển thì không.

::: figure fig:tdm-map-walk {fig=s14-05-map-walk width=0.9}
Một cuộc đi bộ dọc theo các con phố trên một bản đồ với các ô vuông \qty{100}{m} (số liệu giả định). Đường đi dài \qty{700}{m}, còn độ dịch chuyển, mũi tên từ điểm xuất phát tới điểm kết thúc, dài \qty{500}{m}.
:::

## Cộng bằng cách nối đầu với đuôi

Hai độ dịch chuyển, cái này sau cái kia, cho một độ dịch chuyển: tổng của chúng. Để cộng hai vectơ $\mathbf{A}$ và $\mathbf{B}$ bằng hình vẽ, hãy vẽ $\mathbf{A}$ theo tỉ lệ. Vẽ $\mathbf{B}$ theo cùng tỉ lệ, với gốc của nó ở đầu của $\mathbf{A}$. **Tổng vectơ** $\mathbf{A} + \mathbf{B}$ là mũi tên từ gốc của $\mathbf{A}$ tới đầu của $\mathbf{B}$. Một mũi tên mà bạn dời đi vẫn giữ chiều dài và hướng của nó. Ở @fig:tdm-head-to-tail, $\mathbf{A}$ là 3 ô sang ngang và 1 ô lên, và $\mathbf{B}$ là 1 ô sang ngang và 2 ô lên. Tổng của chúng là 4 ô sang ngang và 3 ô lên.

Hình (b) vẽ hai mũi tên theo thứ tự ngược lại. Tổng là cùng một mũi tên, nên $\mathbf{A} + \mathbf{B} = \mathbf{B} + \mathbf{A}$. Hai thứ tự tạo thành các cạnh của một hình bình hành, và tổng là đường chéo của nó. Độ lớn của một tổng không phải là tổng các độ lớn. Một cây thước cho khoảng 3,2 ô với $\mathbf{A}$ và 2,2 ô với $\mathbf{B}$, cộng lại là 5,4, nhưng tổng dài 5 ô.

::: figure fig:tdm-head-to-tail {fig=s14-05-head-to-tail width=1 interactive=tdm-add-vectors}
(a) Vectơ $\mathbf{B}$ được vẽ với gốc của nó ở đầu của $\mathbf{A}$. Tổng $\mathbf{A} + \mathbf{B}$ đi từ gốc của $\mathbf{A}$ tới đầu của $\mathbf{B}$. (b) Hai thứ tự tạo thành một hình bình hành, và tổng là đường chéo của nó.
:::

## Phép trừ

Vectơ $-\mathbf{B}$ có độ lớn của $\mathbf{B}$ và hướng ngược lại. Để trừ một vectơ, hãy cộng vectơ ngược của nó: $\mathbf{A} - \mathbf{B} = \mathbf{A} + (-\mathbf{B})$.

Một ô tô rẽ qua một góc phố với tốc độ đều \qty{10}{m/s} (số liệu giả định), @fig:tdm-subtract. Trước góc phố, vận tốc $\mathbf{v}_1$ của nó hướng về phía đông, còn sau góc phố, vận tốc $\mathbf{v}_2$ hướng về phía bắc. Sự thay đổi của vận tốc là
$$ \Delta\mathbf{v} = \mathbf{v}_2 - \mathbf{v}_1 = \mathbf{v}_2 + (-\mathbf{v}_1) . $$ {#eq:tdm-vel-change}
Vẽ $\mathbf{v}_2$, rồi vẽ $-\mathbf{v}_1$ từ đầu của nó, hướng về phía tây. Mũi tên $\Delta\mathbf{v}$ hướng về phía tây bắc, và một cây thước cho khoảng \qty{14}{m/s}. Tốc độ không thay đổi, nhưng vận tốc thì có, vì hướng của nó thay đổi. Ở Chương 3, sự thay đổi vận tốc trong một khoảng thời gian là gia tốc. Vậy ô tô rẽ với tốc độ đều cũng có gia tốc.

::: figure fig:tdm-subtract {fig=s14-05-subtract width=0.9}
(a) Một ô tô rẽ qua một góc phố với tốc độ đều \qty{10}{m/s}, với vận tốc $\mathbf{v}_1$ trước góc phố và $\mathbf{v}_2$ sau góc phố. (b) Sự thay đổi $\Delta\mathbf{v} = \mathbf{v}_2 + (-\mathbf{v}_1)$ vào khoảng \qty{14}{m/s} về phía tây bắc.
:::

::: example ex:tdm-walk (Một cuộc đi bộ hai chặng)
Một người đi bộ đường dài đi \qty{3.0}{km} về phía đông rồi \qty{4.0}{km} về phía bắc. Hãy tìm quãng đường đã đi và độ dịch chuyển bằng một hình vẽ theo tỉ lệ.

Quãng đường: chiều dài của các chặng là các đại lượng vô hướng, nên quãng đường là $3{,}0 + 4{,}0 = \qty{7.0}{km}$.

Độ dịch chuyển: chọn tỉ lệ \qty{1}{cm} ứng với \qty{1}{km}. Vẽ một mũi tên dài \qty{3.0}{cm} về phía đông, rồi từ đầu mũi tên đó vẽ một mũi tên dài \qty{4.0}{cm} về phía bắc, @fig:tdm-walk-345. Độ dịch chuyển là mũi tên từ điểm xuất phát tới điểm kết thúc. Một cây thước cho \qty{5.0}{cm}, nên độ dịch chuyển là \qty{5.0}{km}. Hướng của nó là 4 về phía bắc ứng với 3 về phía đông, và một thước đo góc đặt trên hình vẽ chỉ khoảng $53^\circ$ tính từ hướng đông về phía bắc.

Kiểm tra: độ dịch chuyển ngắn hơn đường đi \qty{7.0}{km} và dài hơn mỗi chặng. @sec:tdm-pythagoras tìm ra 5,0 từ 3,0 và 4,0 mà không cần thước.
:::

::: figure fig:tdm-walk-345 {fig=s14-05-walk-345 width=0.9}
Cuộc đi bộ của @ex:tdm-walk được vẽ theo tỉ lệ, một ô ứng với \qty{1}{km}. Độ dịch chuyển là \qty{5.0}{km}, ở khoảng $53^\circ$ tính từ hướng đông về phía bắc.
:::

::: check chk:tdm-vectors
1. Hãy xếp thành đại lượng vô hướng và vectơ: thời gian của một cuộc đua, một vận tốc \qty{3}{m/s} về phía nam, một khối lượng, một độ dịch chuyển \qty{20}{m} hướng lên, một tốc độ.
2. Một con ong bay \qty{4}{m} về phía đông rồi \qty{4}{m} về phía tây. Tìm quãng đường và độ dịch chuyển.
3. Bạn cộng hai độ dịch chuyển \qty{3}{m} và \qty{5}{m}. Độ lớn lớn nhất và nhỏ nhất mà tổng có thể có là bao nhiêu? Hãy vẽ hai trường hợp đó.
4. Một quả bóng đập vào một bức tường với \qty{5}{m/s} về phía đông và nảy ngược lại với \qty{5}{m/s} về phía tây. Tìm $\Delta\mathbf{v}$.
:::
