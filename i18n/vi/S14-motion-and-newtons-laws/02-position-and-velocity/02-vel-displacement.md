---
title: Độ dịch chuyển và quãng đường
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/02-vel-displacement.md
source_hash: "e06268fc"
translator: agent
reviewed_by: ""
---

Khi một vật chuyển động, vị trí của nó thay đổi, và có hai cách để nói vật đã đi bao xa. Một cách có dấu, cách kia thì không.

## Sự thay đổi của vị trí

Một vật chuyển động từ vị trí $x_\text{initial}$ tới vị trí $x_\text{final}$. **Độ dịch chuyển** là sự thay đổi vị trí của vật:
$$ \Delta x = x_\text{final} - x_\text{initial}. $$
Kí hiệu $\Delta$, chữ cái Hi Lạp delta viết hoa, có nghĩa là "sự thay đổi của". Luôn lấy giá trị cuối trừ giá trị đầu, không bao giờ làm ngược lại.

Độ dịch chuyển có dấu. Nó dương nếu vật dừng ở phía dương so với chỗ nó bắt đầu, và âm nếu vật dừng ở phía âm. Độ lớn của nó là khoảng cách theo đường thẳng từ điểm đầu tới điểm cuối. Độ dịch chuyển chỉ phụ thuộc vào vị trí đầu và vị trí cuối, không phụ thuộc vào đường đi giữa chúng.

Trong hành lang của @sec:vel-position, học sinh bắt đầu ở \qty{-3.0}{m} và ở \qty{3.4}{m} lúc \qty{8}{s}. Độ dịch chuyển trong \qty{8}{s} này là
$$ \Delta x = \qty{3.4}{m} - (\qty{-3.0}{m}) = +\qty{6.4}{m}. $$
Học sinh đã đi \qty{6.4}{m} về phía cửa sổ, là chiều dương.

::: example ex:vel-negative (Một độ dịch chuyển âm)
Một quả bóng lăn dọc một máng thẳng từ vị trí $+\qty{4}{m}$ tới vị trí \qty{-2}{m}. Tìm độ dịch chuyển của nó.

Vị trí đầu là $+\qty{4}{m}$ và vị trí cuối là \qty{-2}{m}, nên
$$ \Delta x = \qty{-2}{m} - (+\qty{4}{m}) = \qty{-6}{m}. $$
Quả bóng đã đi \qty{6}{m} theo chiều âm.

Kiểm tra: trên đường thẳng, từ $+4$ tới $0$ là \qty{4}{m} và từ $0$ tới $-2$ là thêm \qty{2}{m}. Vậy quả bóng đã đi $4 + 2 = 6$ mét, về phía âm.
:::

## Quãng đường đi được

**Quãng đường đi được** $s$ là độ dài của đường đi, đo dọc theo đường đi. Nó tính mọi mét mà vật đi, theo chiều nào cũng vậy, nên nó không bao giờ âm. Nó không có dấu và không có chiều.

Khi nào $s$ bằng độ lớn của $\Delta x$? Chỉ khi vật chuyển động theo một chiều và không quay lại. Nếu vật quay lại, dù chỉ một lần, thì $s$ lớn hơn độ lớn của $\Delta x$. Vậy quãng đường đi được không bao giờ nhỏ hơn độ lớn của độ dịch chuyển.

## Một chuyến đi rồi về

Một chuyến đi có quay lại cho thấy hai đại lượng khác nhau thế nào. Một con chó đứng cạnh chủ, và người chủ ném một quả bóng đi \qty{30}{m} dọc một lối đi thẳng. Con chó chạy tới chỗ quả bóng, nhưng trên đường về nó dừng lại sau \qty{20}{m} để đánh hơi bãi cỏ. @fig:vel-there-and-back cho thấy chuyến đi trong một hệ quy chiếu có gốc ở người chủ và chiều dương hướng về phía quả bóng.

::: figure fig:vel-there-and-back {fig=s14-02-there-and-back width=0.9}
Chuyến đi của con chó, nhìn từ trên xuống dọc theo trục $x$. Đường đi màu xám đi ra \qty{30}{m} tới quả bóng và quay về \qty{20}{m}; nó được vẽ thành hai đường chỉ để thấy được cả hai phần. Mũi tên màu nhấn là độ dịch chuyển, từ điểm đầu tới điểm cuối.
:::

::: example ex:vel-dog-trip (Đi rồi về)
Tìm độ dịch chuyển và quãng đường đi được của con chó ở @fig:vel-there-and-back.

Con chó bắt đầu ở $x_\text{initial} = 0$ và dừng ở $x_\text{final} = +\qty{10}{m}$, nên độ dịch chuyển của nó là
$$ \Delta x = +\qty{10}{m} - 0 = +\qty{10}{m}. $$
Nó chạy \qty{30}{m} đi ra và \qty{20}{m} quay về, nên quãng đường đi được là
$$ s = \qty{30}{m} + \qty{20}{m} = \qty{50}{m}. $$

Kiểm tra: con chó quay lại một lần, nên $s$ phải lớn hơn độ lớn của $\Delta x$, và \qty{50}{m} lớn hơn \qty{10}{m}. Nếu con chó chạy về hẳn tới chỗ chủ, độ dịch chuyển sẽ là 0 và quãng đường là \qty{60}{m}.
:::

::: check chk:vel-displacement
1. Một ô tô đi dọc một con đường thẳng từ $x = +\qty{120}{m}$ tới $x = +\qty{40}{m}$. Tìm độ dịch chuyển của nó.
2. Một người chạy một vòng đường chạy \qty{400}{m} và dừng ở vạch xuất phát. Hãy cho độ dịch chuyển và quãng đường đi được.
3. Quãng đường đi được có thể nhỏ hơn độ lớn của độ dịch chuyển không? Hãy giải thích.
:::
