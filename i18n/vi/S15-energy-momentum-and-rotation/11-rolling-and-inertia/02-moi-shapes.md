---
title: Hình dạng
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/02-moi-shapes.md
source_hash: "b0b8eba8"
translator: agent
reviewed_by: ""
---

Vòng và đĩa có thể có cùng khối lượng và cùng bán kính. Dùng cùng một mômen lực làm mỗi vật quay quanh trục, thì đĩa tăng vận tốc góc nhanh hơn. Toàn bộ khối lượng của vòng nằm ở vành, còn phần lớn khối lượng của đĩa nằm gần trục. Cách khối lượng phân bố làm mômen quán tính thay đổi bao nhiêu?

## Vòng

Hãy coi vòng mỏng gồm nhiều mẩu nhỏ xếp quanh một đường tròn bán kính $r$. Cho vòng quay quanh trục đi qua tâm, vuông góc với mặt phẳng của vòng. Khi đó mọi mẩu đều cách trục cùng một khoảng $r$. Theo @eq:moi-sum, mỗi mẩu góp khối lượng của nó nhân với $r^2$, và khối lượng các mẩu cộng lại bằng khối lượng $m$ của vòng:
$$ I = m r^2 . $$
Ống thành mỏng là một dãy vòng xếp cạnh nhau, nên mômen quán tính của ống cũng là $m r^2$. Lon đồ uống rỗng gần giống một ống như vậy, nếu bỏ qua hai đáy. Hai đáy có một phần khối lượng ở gần trục hơn, nên lon rỗng thật có mômen quán tính nhỏ hơn một chút.

## Bảng

Ở các vật khác, khối lượng nằm ở nhiều khoảng cách khác nhau tới trục quay. Khi đó việc cộng các mẩu cần đến giải tích, mà sách này không dùng. @tbl:moi-shapes cho các kết quả, còn @fig:moi-shapes vẽ mỗi vật cùng trục quay của nó. Mỗi vật đều đồng chất: khối lượng phân bố đều khắp vật. Bán kính của các vật tròn là $r$, còn chiều dài của thanh là $L$.

| Vật | Trục quay | $I$ | $I/(m r^2)$ |
| --- | --- | --- | --- |
| vòng mỏng, hoặc ống thành mỏng | qua tâm, vuông góc với mặt phẳng vòng | $m r^2$ | 1 |
| đĩa đặc, hoặc trụ đặc | qua tâm, vuông góc với mặt đĩa | $\frac{1}{2} m r^2$ | 0,5 |
| quả cầu đặc | qua tâm | $\frac{2}{5} m r^2$ | 0,4 |
| quả cầu rỗng thành mỏng | qua tâm | $\frac{2}{3} m r^2$ | 0,67 |
| thanh mỏng | qua trung điểm, vuông góc với thanh | $\frac{1}{12} m L^2$ | không dùng |
| thanh mỏng | qua một đầu, vuông góc với thanh | $\frac{1}{3} m L^2$ | không dùng |

: Mômen quán tính của một số vật đồng chất khối lượng $m$ [@urone2022, Section 10.3; @ling2016, Section 10.4]. {#tbl:moi-shapes}

::: figure fig:moi-shapes {fig=s15-11-shapes width=0.85}
Các vật ở @tbl:moi-shapes, mỗi vật có trục quay vẽ bằng đường nét đứt. Đó là vòng, đĩa, quả cầu đặc, quả cầu rỗng, và thanh với hai trục quay. Hãy nhìn xem bao nhiêu phần khối lượng của mỗi vật nằm xa trục quay.
:::

## Vì sao có thứ tự này

Vòng có toàn bộ khối lượng ở vành, nên có tỉ số lớn nhất, bằng 1. Đĩa cùng khối lượng và bán kính có phần lớn khối lượng ở gần trục, nơi khối lượng góp rất ít. Vì vậy đĩa chỉ có mômen quán tính bằng một nửa của vòng. Ở quả cầu đặc, phần khối lượng nằm gần trục còn nhiều hơn. Chỉ dải quanh xích đạo của quả cầu vươn ra tới khoảng cách $r$, và tỉ số giảm xuống 0,4. Quả cầu rỗng có toàn bộ khối lượng trên bề mặt, nhưng các phần gần hai cực lại gần trục. Tỉ số của nó, 0,67, nằm giữa tỉ số của đĩa và của vòng.

Thanh cho thấy một lần nữa tác dụng của trục quay. Với trục ở giữa, không phần nào của thanh cách trục quá $L/2$. Với trục ở một đầu, đầu kia cách trục cả đoạn $L$. Khi đó mômen quán tính đối với một đầu lớn gấp bốn lần đối với trung điểm, vì $\frac{1}{3}$ gấp bốn lần $\frac{1}{12}$.

## Mỗi hình dạng một con số

Với vòng, đĩa và các quả cầu, bảng viết $I$ dưới dạng một con số nhân với $m r^2$. Chia $I$ cho $m r^2$, ta chỉ còn lại con số này. Tỉ số $I/(m r^2)$ không có đơn vị, và không phụ thuộc vào khối lượng hay kích thước của vật. Đĩa nhỏ và đĩa lớn đều có 0,5, còn vòng nhẹ và vòng nặng đều có 1. Vậy $I/(m r^2)$ là một con số riêng cho mỗi hình dạng (cách khối lượng phân bố), chung cho mọi vật cùng hình dạng. Ở đây hình dạng nghĩa là cách khối lượng phân bố trong vật, đặc hay rỗng, chứ không chỉ là hình bên ngoài. Con số này cho biết khối lượng của vật nằm xa trục tới mức nào. Thang đo chạy từ 0, khi toàn bộ khối lượng nằm trên trục, tới 1, khi toàn bộ khối lượng nằm ở vành.

Physlib, một thư viện vật lí viết bằng Lean, định nghĩa quả cầu đặc đồng chất là một vật rắn (RigidBody.solidSphere). Lean là một ngôn ngữ mà máy tính kiểm tra được các chứng minh viết bằng nó. Physlib phát biểu rằng mômen quán tính của quả cầu đối với mọi trục qua tâm là $\frac{2}{5} m r^2$, hiện vẫn chưa có chứng minh (RigidBody.solidSphere_inertiaTensor).

::: example ex:moi-ratio (Đĩa và vòng)
Một đĩa đặc và một vòng mỏng có cùng khối lượng và cùng bán kính. Tìm mômen quán tính của mỗi vật đối với trục của nó, và tỉ số $I/(m r^2)$ của mỗi vật.

Dữ kiện: $m = \qty{2.0}{kg}$ và $r = \qty{0.15}{m}$ cho cả hai vật.

Ước lượng: $m r^2$ vào khoảng $2 \times 0{,}02 = \qty{0.04}{kg m^2}$. Vòng có giá trị gần bằng giá trị này, còn đĩa gần bằng một nửa.

*Tích $m r^2$.* Với cả hai vật,
$$ m r^2 = \qty{2.0}{kg} \times (\qty{0.15}{m})^2 = \qty{0.045}{kg m^2} . $$

*Đĩa.* Theo @tbl:moi-shapes,
$$ I = \frac{1}{2} m r^2 = \frac{1}{2} \times \qty{0.045}{kg m^2} = \qty{0.0225}{kg m^2} . $$

*Vòng.* Theo @tbl:moi-shapes, $I = m r^2 = \qty{0.045}{kg m^2}$.

*Các tỉ số.* Với đĩa, $I/(m r^2) = 0{,}0225/0{,}045 = 0{,}5$. Với vòng, $I/(m r^2) = 0{,}045/0{,}045 = 1$.

Đơn vị: $I$ và $m r^2$ đều tính bằng $\mathrm{kg\,m^2}$, nên tỉ số không có đơn vị.

Kiểm tra: khi khối lượng gấp đôi, cả $I$ lẫn $m r^2$ đều tăng gấp đôi, nên các tỉ số vẫn là 0,5 và 1. Khi bán kính gấp đôi, cả hai tăng gấp bốn, với cùng kết quả.
:::

## Lon đầy

Lon đầy đồ uống khó xếp vào bảng hơn. Vỏ lon là một ống mỏng khoảng \qty{15}{g}, còn đồ uống bên trong có khối lượng khoảng \qty{330}{g}. Khi lon lăn từ trạng thái đứng yên, thành lon quay. Tuy vậy, chất lỏng loãng như nước ngọt trượt so với thành lon, và trên quãng đường ngắn nó hầu như không quay, @fig:moi-cans. Khi đó phần lớn khối lượng chuyển động xuống dọc tấm ván mà không quay.

::: figure fig:moi-cans {fig=s15-11-cans width=0.8}
Hai lon đầy lăn sang phải, nhìn từ phía đầu lon. (a) Đồ uống loãng: thành lon quay, nhưng đồ uống hầu như không quay và trượt theo lon. (b) Súp đặc: súp quay cùng với thành lon, giống một trụ đặc. Hãy nhìn các dấu vẽ trên phần bên trong mỗi lon.
:::

Chỉ thành lon quay, nên $I$ vào khoảng khối lượng của thành lon nhân với $r^2$. Khối lượng $m$ trong $m r^2$ là khối lượng của cả lon, gồm thành lon và đồ uống. Khi đó giá trị gần đúng cho lon đầy là
$$ \frac{I}{m r^2} \approx \frac{\qty{15}{g}}{\qty{15}{g} + \qty{330}{g}} \approx 0.04 . $$
Giá trị này chỉ đúng với chất lỏng loãng và quãng đường ngắn, và nó bỏ qua hai đáy lon. Trên quãng đường dài, thành lon kéo đồ uống quay theo ngày càng nhiều, và tỉ số tăng lên. Lon súp đặc thì khác. Súp quay cùng thành lon, và lon lăn như một trụ đặc, với tỉ số khoảng 0,5. Lon rỗng, có toàn bộ khối lượng ở thành, có tỉ số gần bằng 1. Lon đầy và lon rỗng nhìn bên ngoài giống nhau, nhưng khối lượng của chúng phân bố theo những cách khác nhau. @sec:moi-rolling cho thấy các con số này quyết định cuộc đua ở phần mở đầu như thế nào.

Mômen quán tính trở lại ở Chương 12, nơi vật quay có mômen động lượng $L = I\omega$. Ở trình độ đại học, Chương 8 của Tập M1 tìm các giá trị ở @tbl:moi-shapes bằng giải tích.

::: check chk:moi-shapes
1. Đĩa đặc \qty{4.0}{kg} có bán kính \qty{0.20}{m}. Tìm mômen quán tính của đĩa đối với trục của nó.
2. Quả cầu đặc \qty{6.0}{kg} có bán kính \qty{0.11}{m}. Tìm mômen quán tính của quả cầu đối với trục đi qua tâm.
3. Thanh mỏng \qty{0.50}{kg} dài \qty{1.2}{m}. Tìm mômen quán tính của thanh đối với trung điểm và đối với một đầu.
4. Một vòng, một đĩa đặc, một quả cầu đặc và một quả cầu rỗng thành mỏng có cùng khối lượng và cùng bán kính. Xếp chúng theo thứ tự mômen quán tính, từ lớn nhất.
5. Đĩa giữ nguyên khối lượng, nhưng bán kính tăng gấp đôi. Tìm xem mômen quán tính của đĩa thay đổi bao nhiêu lần, và cho biết $I/(m r^2)$ thay đổi thế nào.
:::
