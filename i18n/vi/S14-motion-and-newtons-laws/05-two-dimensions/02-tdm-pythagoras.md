---
title: Các thành phần vuông góc
source: content/S14-motion-and-newtons-laws/05-two-dimensions/02-tdm-pythagoras.md
source_hash: "4897dbab"
translator: agent
reviewed_by: ""
---

Hình vẽ cho tổng vectơ với độ chính xác bằng bề rộng một nét bút chì. Khi hai vectơ vuông góc với nhau, một định lí cho tổng của chúng mà không cần thước. Mục này tách một vectơ thành hai thành phần như vậy.

## Các thành phần trên giấy kẻ ô

Cho trục $x$ hướng sang phải, hay về phía đông, và trục $y$ hướng lên, hay về phía bắc. Mỗi vectơ $\mathbf{v}$ trong mặt phẳng là tổng của một vectơ dọc theo $x$ và một vectơ dọc theo $y$. Hai vectơ này là các **thành phần vuông góc** của $\mathbf{v}$, và ta viết chúng dưới dạng các số có dấu, $v_x$ và $v_y$. Một thành phần dương khi cùng chiều với trục của nó và âm khi ngược chiều, như trên đường thẳng của Chương 2. Trên giấy kẻ ô với một ô ứng với \qty{1}{m/s}, bạn đếm các ô để đọc các thành phần, @fig:tdm-grid-parts. Để cộng hai vectơ, hãy cộng các thành phần của chúng: ở @fig:tdm-head-to-tail, $3 + 1 = 4$ sang ngang và $1 + 2 = 3$ lên.

## Độ lớn theo định lí Pythagoras

Vectơ và hai thành phần của nó tạo thành một tam giác vuông, và vectơ là cạnh dài. Định lí Pythagoras (math3:S12, Chương 9) cho độ lớn
$$ v = \sqrt{v_x^2 + v_y^2} . $$ {#eq:tdm-pythagoras}
Quy tắc này chỉ đúng khi hai thành phần vuông góc với nhau.

Một máy bay không người lái bay về phía trước với $v_x = \qty{8}{m/s}$ và bay lên với $v_y = \qty{6}{m/s}$ (số liệu giả định), hình (a). Tốc độ của nó là $v = \sqrt{8^2 + 6^2} = \sqrt{100} = \qty{10}{m/s}$. Ở hình (b), các thành phần là $v_x = \qty{-4}{m/s}$ và $v_y = \qty{-3}{m/s}$, nhưng bình phương của chúng là dương, nên $v = \sqrt{16 + 9} = \qty{5}{m/s}$. Dấu của các thành phần cho hướng; độ lớn không bao giờ âm. Với cuộc đi bộ của @ex:tdm-walk, $\sqrt{3{,}0^2 + 4{,}0^2} = \qty{5.0}{km}$, đúng chiều dài mà cây thước đã cho.

::: figure fig:tdm-grid-parts {fig=s14-05-grid-parts width=0.9}
Một vận tốc và các thành phần vuông góc của nó trên giấy kẻ ô, một ô ứng với \qty{1}{m/s}. (a) Các thành phần \qty{8}{m/s} và \qty{6}{m/s} cho độ lớn \qty{10}{m/s}. (b) Các thành phần \qty{-4}{m/s} và \qty{-3}{m/s} cho độ lớn \qty{5}{m/s}.
:::

## Hướng dưới dạng một tỉ số

Các thành phần cũng cho hướng. Ở @fig:tdm-direction, ba tam giác vuông có các thành phần sang ngang 4 và lên 3, sang ngang 8 và lên 6, và sang ngang 12 và lên 9. Tỉ số của các thành phần trong mỗi tam giác là như nhau, nên các tam giác có cùng hình dạng, và các cạnh dài của chúng song song với nhau. Theo định lí Pythagoras, các cạnh dài là 5, 10 và 15. Vậy "lên 3 ứng với sang ngang 4" gọi tên một hướng, với mọi độ lớn. Trong cuốn sách này, ta nêu một hướng bằng một tỉ số như vậy, hoặc bằng một thước đo góc trên một hình vẽ theo tỉ lệ. Một khóa học sau sẽ nêu nó bằng một góc, với lượng giác.

::: figure fig:tdm-direction {fig=s14-05-direction width=0.9}
Ba tam giác vuông với các thành phần 4 và 3, 8 và 6, và 12 và 9. Mỗi tam giác có tỉ số lên 3 ứng với sang ngang 4, nên các cạnh dài 5, 10 và 15 chỉ cùng một hướng.
:::

## Từ độ lớn và hướng tới các thành phần

Có thể đi theo chiều ngược lại, từ độ lớn và hướng tới các thành phần không? Có: khi bạn biết độ lớn của một vectơ và tỉ số giữa các thành phần, một tam giác cùng hình dạng sẽ cho các thành phần.

::: example ex:tdm-climb (Các thành phần từ một độ lớn và một tỉ số)
Một máy bay không người lái bay lên với \qty{6.5}{m/s} dọc theo một đường thẳng lên cao 5 mét cho mỗi 12 mét theo phương ngang (số liệu giả định). Tìm $v_x$ theo phương ngang và $v_y$ hướng lên.

Hình dạng: một tam giác với các thành phần 12 và 5 có cạnh dài $\sqrt{12^2 + 5^2} = \sqrt{169} = 13$.

Tỉ lệ: tam giác vận tốc có cùng hình dạng, với cạnh dài 6,5 thay vì 13. Vậy mỗi cạnh dài bằng $6{,}5/13 = 0{,}5$ lần: $v_x = 0{,}5 \times 12 = \qty{6.0}{m/s}$ và $v_y = 0{,}5 \times 5 = \qty{2.5}{m/s}$.

Kiểm tra: $\sqrt{6{,}0^2 + 2{,}5^2} = \sqrt{42{,}25} = \qty{6.5}{m/s}$, đúng tốc độ của máy bay không người lái, và mỗi thành phần nhỏ hơn độ lớn, như phải thế.
:::

Mỗi thành phần của một vectơ ngắn hơn vectơ đó, hoặc dài bằng nó khi thành phần kia bằng không. Định lí Pythagoras cho thấy lí do: $v^2 = v_x^2 + v_y^2$ ít nhất bằng $v_x^2$. Chương 10 tách trọng lượng của một vật trên một mặt dốc thành các thành phần vuông góc theo cùng cách này.

::: check chk:tdm-pythagoras
1. Một vận tốc có các thành phần $v_x = \qty{5}{m/s}$ và $v_y = \qty{12}{m/s}$. Tìm độ lớn của nó.
2. Một vận tốc có độ lớn \qty{10}{m/s} và thành phần $v_x = \qty{6}{m/s}$. $v_y$ có thể bằng bao nhiêu?
3. "Lên 2 ứng với sang ngang 3" và "lên 4 ứng với sang ngang 6" có cho cùng một hướng không? Còn "lên 2 ứng với sang ngang 3" và "lên 3 ứng với sang ngang 2" thì sao?
4. Một vectơ có $v_x = \qty{3}{m/s}$ và $v_y = \qty{2}{m/s}$, và một vectơ thứ hai có $v_x = \qty{1}{m/s}$ và $v_y = \qty{4}{m/s}$. Hai vectơ này có phải là các thành phần vuông góc của tổng của chúng không? Tìm độ lớn của tổng.
:::
