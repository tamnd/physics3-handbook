---
title: Những quan niệm sai về tĩnh học
source: content/M1-mechanics/10-statics/07-statics-misconceptions.md
source_hash: "e115b6fc"
translator: agent:m1ch10
reviewed_by: ""
---

Tĩnh học trông có vẻ đơn giản vì không có gì chuyển động, và chính điều đó làm cho một số ý tưởng sai dễ tồn tại. Các nghiên cứu về học sinh làm cân bằng các vật trên một điểm tựa cho thấy nhiều em dự đoán sự cân bằng từ khối lượng ở mỗi bên, và ít em dùng mômen lực để giải thích nó [@ortiz2005]. Mỗi khối dưới đây nêu một ý tưởng, nói vì sao nó sai và chỉ ra chỗ trong bài giải quyết nó.

::: misconception mis:equilibrium-no-forces (Một vật đứng yên thì không có lực nào tác dụng lên nó)
"Quyển sách trên bàn không chuyển động, nên không có lực nào tác dụng lên nó." Một vật đứng yên có hợp lực bằng không, chứ không phải không có lực. Quyển sách chịu trọng lượng của nó và phản lực pháp tuyến của mặt bàn, hai lực bằng nhau và ngược chiều. Tấm biển trong @ex:sign-cable có ba lực tác dụng lên thanh của nó, và không lực nào nhỏ. Sự cân bằng còn cần tổng mômen lực bằng không, và các lực có tổng bằng không vẫn có thể làm một vật quay, như ngẫu lực trên @fig:equilibrium-two-conditions. Xem @sec:equilibrium.
:::

::: misconception mis:cg-inside-body (Trọng tâm luôn nằm trong vật)
"Trọng tâm là một điểm của vật, nơi bạn có thể cầm nó." Một chiếc nhẫn, một chiếc boomerang và một thanh giá đỡ hình chữ L có trọng tâm nằm ngoài vật, trong không khí (@exr:l-bracket, @mis:cm-inside-body). Một món đồ chơi giữ thăng bằng trên một điểm dùng chính điều này. Trên @fig:misconception-cg-must-be-in-body, hai cái nĩa cắm vào một nút bần buông xuống ở hai bên vành của một cái cốc, và trọng tâm của món đồ chơi nằm dưới vành cốc, ở ngoài phần vật chất. Vì nó nằm dưới điểm tựa, một lần nghiêng nâng nó lên, và món đồ chơi ở trạng thái bền. Xem @sec:centre-of-gravity và @sec:stability.
:::

::: figure fig:misconception-cg-must-be-in-body {fig=m1-10-misconception-cg-must-be-in-body width=1}
Hai cái nĩa cắm vào một nút bần, với một cây tăm xuyên qua nút bần và tựa trên vành của một cái cốc. Cán của các nĩa buông xuống ở bên ngoài cái cốc. Trọng tâm của món đồ chơi nằm dưới vành cốc, trong khoảng không giữa hai cái nĩa. (a) Khi đứng yên, nó nằm ngay dưới điểm tựa. (b) Khi món đồ chơi nghiêng, trọng tâm được nâng lên và dịch sang một bên, và trọng lượng của nó làm món đồ chơi quay trở lại.
:::

::: misconception mis:equal-masses-balance (Một vật cân bằng tại chỗ có khối lượng ở hai bên bằng nhau)
"Cắt một cây gậy bóng chày tại điểm cân bằng của nó, và hai mảnh có khối lượng bằng nhau." Một vật cân bằng tại chỗ các mômen của trọng lượng các phần của nó triệt tiêu nhau, chứ không phải tại chỗ các khối lượng bằng nhau. Đầu to của cây gậy ngắn và nặng, còn cán dài và nhẹ, và cánh tay đòn dài của cán bù cho khối lượng nhỏ của nó. Vì vậy mảnh có đầu to nặng hơn. Đây là định luật đòn bẩy, @eq:lever-law, áp dụng cho các phần của một vật [@ortiz2005]. Xem @sec:levers-and-beams.
:::

::: misconception mis:torque-about-pivot (Phải lấy mômen lực đối với điểm tựa)
"Phương trình mômen lực phải viết đối với điểm tựa, hoặc đối với tâm của vật." Khi hợp lực bằng không, tổng mômen lực như nhau đối với mọi điểm, @der:torque-any-point. Vậy bạn có thể chọn điểm. Điểm tốt nhất là nơi một lực chưa biết tác dụng, như ở chân thang trong @der:ladder-slip. Một điểm thứ hai cho một phép kiểm tra. Xem @sec:equilibrium.
:::

::: misconception mis:tips-at-edge (Một vật bị lật khi trọng tâm của nó ở phía trên mép của mặt chân đế)
"Cái hộp bị lật khi trọng tâm của nó tới mép." Tại mép, cái hộp ở trạng thái cân bằng, một cân bằng không bền, ở đỉnh của đường cong trên @fig:stability-energy. Nó bị lật khi trọng tâm vượt qua mép. Dưới góc lật, trọng lượng làm cái hộp quay trở về mặt đáy của nó; vượt quá góc đó, trọng lượng làm nó đổ. Xem @sec:stability.
:::

::: misconception mis:heavier-more-stable (Một vật nặng hơn thì luôn vững hơn)
"Một cái hộp nặng khó lật, nên khối lượng làm cho vật vững." Góc lật, @eq:tipping-angle, phụ thuộc vào hình dạng và vị trí của trọng tâm, chứ không phụ thuộc vào khối lượng. Một cái hộp nặng cần một cú đẩy lớn hơn để tới góc lật, vì hàng rào năng lượng tăng theo khối lượng, nhưng nó bị lật ở cùng góc với một cái hộp nhẹ có cùng hình dạng. Một vật nặng đặt cao trên một vật làm giảm góc lật của vật đó dù nó làm tăng khối lượng, như hàng hóa trên nóc một chiếc xe buýt trong @ex:bus-tipping. Xem @sec:stability.
:::
