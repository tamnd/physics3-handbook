---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/10-faraday-law/08-far-misconceptions.md
source_hash: "27a3f29d"
translator: agent:m1ch07
reviewed_by: ""
---

Có năm [ý tưởng sai về cảm ứng]{.idx key="quan niệm sai!về cảm ứng"} hay gặp. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:far-strong-field (Một từ trường mạnh tạo ra dòng điện trong một vòng dây)
Một từ trường không đổi không tạo ra dòng điện nào trong một vòng dây đứng yên, dù nó mạnh đến đâu. Faraday đã tìm một dòng điện như vậy trong khoảng mười năm mà không thấy (@sec:far-induction). Suất điện động là tốc độ biến thiên của từ thông, @eq:far-faraday, chứ không phải từ thông. Một cuộn dây trong từ trường không đổi $\qty{3}{T}$ của một [nam châm MRI]{.idx} không có suất điện động khi nó nằm yên. Một cuộn dây trong từ trường của Trái Đất, $\qty{50}{\mu T}$, có suất điện động khi bạn xoay nó (@exr:far-earth-coil). Trong @fig:far-coil-pulse, suất điện động bằng không tại thời điểm từ thông lớn nhất.
:::

::: misconception mis:far-oppose-field (Dòng điện cảm ứng luôn tạo ra một từ trường ngược chiều với từ trường ngoài)
Quy tắc Lenz nói rằng dòng điện cảm ứng chống lại sự biến thiên của từ thông, chứ không chống lại từ thông (@sec:far-lenz). Khi từ thông qua một vòng dây tăng, từ trường của dòng điện cảm ứng ngược chiều với từ trường ngoài. Khi từ thông giảm, từ trường của dòng điện cảm ứng cùng chiều với từ trường ngoài, và nó làm từ thông giảm chậm hơn. Trong @fig:far-coil-pulse, suất điện động có một dấu khi nam châm lại gần và dấu kia khi nó rời đi, dù từ trường của nam châm luôn hướng theo cùng một chiều qua cuộn dây.
:::

::: misconception mis:far-field-work (Từ trường thực hiện công đẩy dòng điện chạy)
Lực từ tác dụng lên một điện tích chuyển động vuông góc với vận tốc của nó, nên nó không thực hiện công. Với thanh trên hai thanh ray, năng lượng biến thành nhiệt trong điện trở là do người hay vật đẩy thanh cung cấp (@sec:far-motional). Công suất của lực đẩy, $Fv$, bằng công suất $\mathcal{E}I$ trong mạch, @eq:far-rod-power. Lực từ biến lực đẩy dọc theo thanh ray thành lực đẩy các điện tích dọc theo thanh, như @fig:far-rod-charges cho thấy. Không có lực đẩy, thanh chậm dần, và động năng của nó biến thành nhiệt (@der:far-coast).
:::

::: misconception mis:far-voltmeter (Một vôn kế mắc giữa hai điểm trong một từ trường biến thiên đo một điện áp xác định)
Trong một từ trường biến thiên, điện trường có rôta, @eq:far-curl, và tích phân đường của nó giữa hai điểm phụ thuộc vào đường đi (@sec:far-induced-field). Không có điện thế, nên không có một điện áp duy nhất giữa hai điểm. Một [vôn kế]{.idx sub="trong từ trường biến thiên"} đo tích phân đường dọc theo chính các dây đo của nó và mạch. Hai vôn kế nối vào cùng hai điểm, với các dây đo nằm ở hai bên của một ống dây có dòng điện biến thiên, chỉ các giá trị khác nhau, @fig:far-two-voltmeters. Hiệu số là suất điện động của vòng mà hai bộ dây đo tạo thành, $-\mathrm{d}\Phi_B/\mathrm{d}t$ của từ thông qua vòng đó.
:::

::: figure fig:far-two-voltmeters {fig=e1-10-two-voltmeters width=0.8}
Hai vôn kế nối vào cùng hai điểm $P$ và $Q$ (không theo tỉ lệ). Mỗi vôn kế có dây dương nối vào $P$. Từ thông của một ống dây tăng với tốc độ \qty{1.0}{V}, và một vòng có hai điện trở bao quanh nó. Dòng điện trong vòng là $\qty{1.0}{V}/\qty{1000}{\ohm} = \qty{1.0}{mA}$. Vôn kế bên trái và $R_1$ tạo thành một vòng không có từ thông biến thiên bên trong, nên vôn kế bên trái chỉ điện áp dọc theo $R_1$, \qty{-0.10}{V}. Vôn kế bên phải chỉ điện áp dọc theo $R_2$, \qty{0.90}{V}. Hiệu số, \qty{1.0}{V}, là suất điện động dọc theo vòng mà các dây đo của hai vôn kế tạo thành.
:::

::: misconception mis:far-pipe-magnetic (Một nam châm rơi chậm trong một ống đồng vì đồng hút nam châm)
Đồng và nhôm không có từ tính: nam châm không dính vào chúng, và một nam châm đứng yên trong một ống đồng không chịu lực nào từ ống. Lực này là do các dòng điện Foucault mà nam châm chuyển động gây ra trong ống (@sec:far-eddy). Nó tỉ lệ với tốc độ, nên bằng không khi nam châm đứng yên. Nó tỉ lệ với độ dẫn điện của ống, nên nam châm rơi nhanh hơn trong nhôm so với trong đồng, và rơi tự do trong một ống nhựa cùng kích thước (@lab:far-magnet-pipe). Một vết cắt dọc theo chiều dài ống chặn các vòng dòng điện, và nam châm rơi gần như tự do.
:::
